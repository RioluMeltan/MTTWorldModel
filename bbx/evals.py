"""Paired, seeded evaluation over the full public family."""

from dataclasses import replace
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import re

import numpy as np

from . import __version__
from .amortized import default_amortized
from .belief import ExactBelief, complete_counterfactual, predict_counterfactual
from .changes import make_change
from .contracts import ProbeSpace, Selection
from .costs import EPA_COST_TABLE
from .family import FamilyConfig, enumerate_family, oracle_results_section, sample_family
from .identify import equivalence_classes
from .loop import SharedEIG, _candidate_belief, run_episode
from .metrics import change_latency, episode_metrics, expected_calibration_error, probes_to_decision
from .resistors import ResistorSimulator, networks
from .selectors import DecisionStopRule, ExpectedInfoGainPerCostSelector, MaxDisagreementSelector, RandomSelector
from .sim import BoardSimulator
from .smc import ParticleBelief
from .surrogate import default_surrogate

METRICS = ("probes_to_identify", "solved@B", "top1_acc", "cf_rmse_x",
           "cf_rmse_speed", "cf_coverage", "ece")
BASELINES = ("random", "fixed", "map_only", "disagreement", "eig", "eig_per_cost", "smc")


class FixedSelector:
    name = "fixed"

    def __init__(self):
        self.index = 0

    def select(self, belief, probes, sensor, predictor):
        selection = Selection(probes[self.index % len(probes)], {"index": self.index})
        self.index += 1
        return selection


class _PerCostSharedEIG:
    """Share the cached unit-cost EIG decision but expose the eig_per_cost row."""

    name = "eig_per_cost"

    def __init__(self, shared):
        self.shared = shared

    def select(self, belief, probes, sensor, predictor):
        selection = self.shared.select(belief, probes, sensor, predictor)
        info = float(selection.rationale.get("expected_info_bits", 0.0))
        after = float(selection.rationale.get("expected_entropy_after", 0.0))
        return Selection(selection.probe, {
            "criterion": "eig_per_cost",
            "expected_info_bits": info,
            "expected_entropy_after": after,
            "cost": 1.0,
            "info_per_cost": info,
        })


class _SharedCostEIG:
    """Cost-aware EIG with the same first-decision cache as SharedEIG."""

    name = "eig_per_cost"

    def __init__(self, prior, cost_table):
        self.prior = prior
        self.first = None
        self.selector = ExpectedInfoGainPerCostSelector(cost=cost_table.cost)

    def select(self, belief, probes, sensor, predictor):
        if belief is self.prior:
            if self.first is None:
                self.first = self.selector.select(belief, probes, sensor, predictor)
            return self.first
        weights = belief.posterior()
        active = np.flatnonzero(weights)
        view = ExactBelief([belief.worlds[i] for i in active], predictor, np.log(weights[active]))
        return self.selector.select(view, probes, sensor, predictor)


def _cost_evaluation(n_worlds, budget, seed, family, sim, probes, prior, classes):
    """Expected EPA-analogue probe cost to reach 0.9 mass on the true class."""
    cost_n = min(30, n_worlds)
    hidden_worlds = sample_family(cost_n, rng=np.random.default_rng((seed, 99)))
    results = {}
    shared_eig = _SharedCostEIG(prior, EPA_COST_TABLE)
    for name in ("eig_per_cost", "random"):
        costs = []
        solved = []
        for i, hidden in enumerate(hidden_worlds):
            selector = (
                shared_eig if name == "eig_per_cost"
                else RandomSelector(int(np.random.SeedSequence((seed, i, 1)).generate_state(1)[0]))
            )
            trace = run_episode(
                hidden, sim, selector, family=family, prior=prior,
                budget=budget, seed=seed, episode_index=i, scenario="eval",
            )
            true_class = classes[hidden]
            total = 0.0
            reached = False
            for step, row in zip(trace.steps, trace.meta["posteriors"], strict=True):
                total += EPA_COST_TABLE.cost(step.probe)
                mass = sum(row.get(str(j), 0.0) for j in true_class)
                if mass >= 0.9:
                    reached = True
                    break
            costs.append(total)
            solved.append(reached)
        results[name] = {
            "expected_cost_to_decision_usd": float(np.mean(costs)) if costs else 0.0,
            "right_decision_rate": float(np.mean(solved)) if solved else 0.0,
        }
    results["n_worlds"] = cost_n
    return results


def _cost_lines(n_worlds, budget, seed, mean_decision, cost_eval):
    lines = [
        "## cost / value of information",
        "",
        "Selector `eig_per_cost` uses the R-42 EPA-analogue probe cost map (entry 0 visual "
        "$40.50, entry 1 vacuum $371.81, entry 2 mechanical $1,490 per pipe [K11]); the "
        "anchor arithmetic is `net VOI = E[decision improvement] - acquisition cost`. The "
        "decision action is the launch with highest posterior-expected exit speed (timeout "
        "utility 0). A stop is certified only when every observationally distinct "
        "finite-prior class favors that action; any allowed probe observation can then "
        "only reweight those classes. Unresolved episodes count as B+1; a prior stop "
        "counts as 0. The reported `probes_to_decision` uses this rule, not the earlier "
        "MAP-confidence proxy.",
        "",
        "| cost metric | value |",
        "|---|---|",
        f"| probes_to_decision | {mean_decision:.5f} |",
        "",
        f"Cost evaluation (R-62): N={cost_eval['n_worlds']} worlds, B={budget}, seed={seed}; "
        "right decision is posterior mass >= 0.90 on the true equivalence class, and an "
        "unresolved episode is charged the cost it actually spent through the budget.",
        "",
        "| cost selector | expected_cost_to_decision_usd | right_decision_rate |",
        "|---|---|---|",
        f"| cost/eig_per_cost | {cost_eval['eig_per_cost']['expected_cost_to_decision_usd']:.5f} | "
        f"{cost_eval['eig_per_cost']['right_decision_rate']:.5f} |",
        f"| cost/random | {cost_eval['random']['expected_cost_to_decision_usd']:.5f} | "
        f"{cost_eval['random']['right_decision_rate']:.5f} |",
        "",
    ]
    return lines


def held_out(traces, probes, rng):
    """Same unseen probes across baselines. Exhaust each shuffled cycle before reuse."""
    used = {s.probe for trace in traces for s in trace.steps}
    pool = [p for p in probes if p not in used]
    if not pool:
        raise ValueError("no shared held-out probes remain, reduce the budget")
    result = []
    while len(result) < 20:
        result.extend(pool[i] for i in rng.permutation(len(pool)))
    return result[:20]


def _score(trace, prior, held, simulator, hidden, true_class, *, point_forecast=False):
    # Commit all predictions before querying judge outcomes. Evaluation-only metadata
    # stays on this local copy and never enters a selector or a replay endpoint.
    row = trace.meta["posteriors"][-1]
    if point_forecast:
        row = {max(row, key=row.get): 1.0}
    belief = ExactBelief([prior.worlds[int(i)] for i in row], prior.predictor,
                         np.log(list(row.values())))
    predictions = [predict_counterfactual(belief, p, prior.predictor) for p in held]
    records = [complete_counterfactual(pred, simulator.run(hidden, p))
               for pred, p in zip(predictions, held, strict=True)]
    meta = dict(trace.meta, true_class=true_class, counterfactuals=records,
                board_width=simulator.board.width)
    return episode_metrics(replace(trace, meta=meta))


def _summary(scores):
    means = scores.mean(axis=0)
    means[-1] = expected_calibration_error(scores[:, -1], scores[:, 2])
    return means


def _cells(values, samples):
    low, high = np.percentile(samples, [2.5, 97.5], axis=0)
    return " | ".join(f"{x:.5f} [{lo:.5f}, {hi:.5f}]"
                      for x, lo, hi in zip(values, low, high, strict=True))


def _evaluate(n_worlds, budget, seed, all_models, *, resistors=False):
    """Use the same prior, loop, selectors and scoring for both domains."""
    rng = np.random.default_rng((seed, 0))
    if resistors:
        family = networks()
        sim = ResistorSimulator()
        # The finite second domain is smaller than the default episode count.
        hidden_worlds = []
        while len(hidden_worlds) < n_worlds:
            hidden_worlds.extend(family[i] for i in rng.permutation(len(family)))
        hidden_worlds = hidden_worlds[:n_worlds]
    else:
        hidden_worlds = sample_family(n_worlds, rng=rng)
        family = enumerate_family()
        sim = BoardSimulator()
    probes = ProbeSpace().probes()
    grid = sim.simulate_grid(family, probes)
    prior = _candidate_belief(grid, probes)
    decision_rule = DecisionStopRule(grid)
    groups = equivalence_classes(prior.worlds, probes, prior.predictor)
    classes = {family[i]: group for group in groups for i in group}
    eig = SharedEIG(prior)
    smc_prior = ParticleBelief(prior.worlds, prior.predictor, n_particles=len(prior.worlds), seed=seed)
    smc_eig = SharedEIG(smc_prior)
    change_eig = SharedEIG(prior)
    change_at = 4 if budget >= 5 else budget - 1
    change_detected = []
    change_recovered = []
    change_latencies = []
    false_alarms = []
    decision_steps = []
    scores = {name: [] for name in BASELINES}
    ablations = ("random", "eig") if all_models else ()
    for name in ablations:
        scores[name + "_map_forecast"] = []
    for i, hidden in enumerate(hidden_worlds):
        selectors = {
            "random": RandomSelector(int(np.random.SeedSequence((seed, i, 1)).generate_state(1)[0])),
            "fixed": FixedSelector(), "map_only": eig,
            "disagreement": MaxDisagreementSelector(), "eig": eig,
            "eig_per_cost": _PerCostSharedEIG(eig), "smc": smc_eig,
        }
        traces = {
            name: run_episode(hidden, sim, selector, family=family,
                              prior=smc_prior if name == "smc" else prior,
                              budget=budget, seed=seed, episode_index=i,
                              scenario="eval", map_only=name == "map_only")
            for name, selector in selectors.items()
        }
        held = held_out(traces.values(), probes, np.random.default_rng((seed, i, 2)))
        for name, trace in traces.items():
            scores[name].append(_score(trace, prior, held, sim, hidden, classes[hidden]))
        decision_steps.append(probes_to_decision(traces["eig_per_cost"], rule=decision_rule))
        for name in ablations:
            scores[name + "_map_forecast"].append(
                _score(traces[name], prior, held, sim, hidden, classes[hidden], point_forecast=True)
            )

        if resistors:
            continue  # No board-specific change injection in a static circuit.
        event = make_change(hidden, change_at, np.random.default_rng((seed, i, 4)))
        changed = run_episode(hidden, sim, change_eig, family=family, prior=prior,
                              budget=budget, seed=seed, episode_index=i,
                              scenario="change", change=event)
        control = run_episode(hidden, sim, change_eig, family=family, prior=prior,
                              budget=budget, seed=seed, episode_index=i,
                              scenario="control")
        latency = change_latency(changed)
        change_detected.append(latency["detected_after"] is not None)
        if latency["detected_after"] is not None:
            change_latencies.append(latency["detected_after"])
        if latency["recovered_after"] is not None:
            change_recovered.append(latency["recovered_after"])
        false_alarms.append(bool(control.meta["invalid_steps"]))

    if resistors:
        lines = [
            "## Resistors", "",
            f"seed={seed}  N={n_worlds} episodes  B={budget}  bbx={__version__}  "
            f"networks={len(family)}  terminal classes={len(groups)}", "",
            "Six terminals, chain, ring, star and equivalent mesh. Edge resistances are "
            "0.2, 0.35 and 0.5 kΩ, multiplied by six for the mesh. "
            "Seeded permutations repeat with independent episode noise. Paired 95% bootstrap "
            "intervals resample episodes, not distinct topologies (1,000 resamples).", "",
            "Drive from nodes 0–2 to nodes 3–5 at 2, 3 or 4 mA. Observe nodes 0–2 relative "
            "to the return. Held-out errors use node 0 voltage divided by 12 V and node 1 "
            "voltage divided by drive current (kΩ). Coverage uses all three channels.", "",
            "| resistor baseline | probes_to_identify | solved@B | top1_acc | "
            "cf_rmse_V0_full_scale | cf_rmse_V1_per_mA_kΩ | cf_coverage | ece |",
            "|" + "---|" * (1 + len(METRICS)),
        ]
    else:
        lines = _board_header(n_worlds, budget, seed, family)
    draws = np.random.default_rng((seed, 3)).integers(n_worlds, size=(1000, n_worlds))
    prefix = "resistors/" if resistors else ""
    for name, rows in scores.items():
        data = np.asarray(rows, dtype=float)
        samples = np.array([_summary(data[d]) for d in draws])
        lines.append(f"| {prefix}{name} | {_cells(_summary(data), samples)} |")
    ambiguous = np.array([len(classes[w]) > 1 for w in hidden_worlds])
    rate = _cells([ambiguous.mean()], ambiguous[draws].mean(axis=1, keepdims=True))
    if resistors:
        lines.extend(["", f"resistors/identifiability_rate = {rate}", ""])
        if all(row[0] == 1 for rows in scores.values() for row in rows):
            lines.extend(["All methods reached the true terminal class on the first probe "
                          "in every episode. This run cannot establish a probe-count advantage.", ""])
        return "\n".join(lines)
    cost_eval = _cost_evaluation(n_worlds, budget, seed, family, sim, probes, prior, classes)
    return _board_report(lines, rate, change_at, change_latencies, change_recovered,
                         change_detected, false_alarms, all_models, decision_steps,
                         n_worlds, budget, seed, cost_eval)


def _board_header(n_worlds, budget, seed, family):
    return [
        "# BLACK BOX evaluation", "",
        f"seed={seed}  N={n_worlds}  B={budget}  bbx={__version__}  worlds={len(family)}",
        "", f"Family configuration `{FamilyConfig()}`", "",
        "Means over worlds with paired 95% bootstrap intervals (1,000 resamples). "
        "ECE uses all worlds and is recomputed per resample.", "",
        "| baseline | " + " | ".join(METRICS) + " |",
        "|" + "---|" * (1 + len(METRICS)),
    ]


def _board_report(lines, rate, change_at, change_latencies, change_recovered,
                  change_detected, false_alarms, all_models, decision_steps=(),
                  n_worlds=0, budget=0, seed=0, cost_eval=None):
    mean_latency = (
        f"{float(np.mean(change_latencies)):.5f}" if change_latencies else "—"
    )
    mean_recovery = (
        f"{float(np.mean(change_recovered)):.5f}" if change_recovered else "—"
    )
    detected_rate = float(np.mean(change_detected)) if change_detected else 0.0
    false_alarm_rate = float(np.mean(false_alarms)) if false_alarms else 0.0
    lines.extend([
        "", f"identifiability_rate = {rate}", "",
        "MAP-only uses EIG and collapses to its MAP after each observation. "
        "Fixed cycles through the public probe order. SMC uses the full candidate-family "
        "particle count with zero jitter here; this row is not a particle-scaling test.", "",
        "Each world uses 20 shared unseen probes, repeating shuffled cycles when necessary. "
        "RMSE is normalized by board width or launch speed. Coverage averages the "
        "marginal 90% intervals across all three noiseless channels.", "",
        "## change", "",
        f"Change at step {change_at}; control is the same episode without a change event.",
        "",
        "| change scenario | detected_rate | change_latency | recovery_probes | false_alarm_rate |",
        "|---|---|---|---|---|",
        f"| change vs control | {detected_rate:.5f} | {mean_latency} | {mean_recovery} | "
        f"{false_alarm_rate:.5f} |",
        "",
        f"counts: detected {int(np.sum(change_detected))}/{len(change_detected)} · change_latency over "
        f"{len(change_latencies)} detected · recovery_probes mean over {len(change_recovered)} recovered "
        f"(of {len(change_latencies)} detected, within budget) · false alarms "
        f"{int(np.sum(false_alarms))}/{len(false_alarms)} control episodes",
        "",
    ])
    surrogate = default_surrogate()
    sm = surrogate.metadata
    rmse = sm.get("prediction_rmse", [float("nan")] * 3)
    threshold = sm.get("accuracy_threshold", [float("nan")] * 3)
    lines.extend([
        "## surrogate",
        "",
        f"MLP trained on {sm.get('n_samples', '—')} simulator pairs; held-out "
        f"{sm.get('heldout_worlds', '—')} worlds; required channel RMSE <= 2x sensor sigma "
        f"({threshold[0]:g}, {threshold[1]:g}, {threshold[2]:g}).",
        "Surrogate values below come from saved model metadata, not a fresh benchmark in this "
        "evaluation. Training pairs were sampled with replacement; the saved speed ratio "
        "depends on the machine that produced the weights.",
        "",
        "| surrogate metric | speedup | heldout_rmse_x | heldout_rmse_speed | heldout_rmse_time | accuracy_ok | verdict |",
        "|---|---|---|---|---|---|---|",
        f"| surrogate | {float(sm.get('speedup', 0.0)):.4f}x | {rmse[0]:.5f} | "
        f"{rmse[1]:.5f} | {rmse[2]:.5f} | {bool(sm.get('accuracy_ok', False))} | "
        f"{sm.get('verdict', 'losing')} |",
        "",
    ])
    amortized = default_amortized()
    am = amortized.metadata
    mean_decision = float(np.mean(decision_steps)) if decision_steps else float("nan")
    if cost_eval is None:
        cost_eval = {
            "n_worlds": min(30, n_worlds),
            "eig_per_cost": {"expected_cost_to_decision_usd": 0.0, "right_decision_rate": 0.0},
            "random": {"expected_cost_to_decision_usd": 0.0, "right_decision_rate": 0.0},
        }
    lines.extend(_cost_lines(n_worlds, budget, seed, mean_decision, cost_eval))
    lines.extend([
        "## amortised posterior",
        "",
        f"Fixed-probe histories, {am.get('n_worlds', 100)} held-out worlds; "
        f"{am.get('n_episodes', '—')} training episodes.",
        "The scores below are saved model metadata, not a fresh score on this evaluation sample.",
        "",
        "| posterior | top1_acc | ece |",
        "|---|---|---|",
        f"| ExactBelief | {float(am.get('exact_top1_acc', 0.0)):.5f} | {float(am.get('exact_ece', 0.0)):.5f} |",
        f"| Amortised | {float(am.get('amortized_top1_acc', 0.0)):.5f} | {float(am.get('amortized_ece', 0.0)):.5f} |",
        "",
        f"Amortised posterior verdict: {am.get('verdict', 'losing')}.",
        "",
    ])
    if all_models:
        lines.extend([
            "## Forecast ablations", "",
            "Rows ending in `_map_forecast` use only the most likely world for unseen "
            "probe predictions. Each shares its parent row’s observations, posterior and "
            "held-out probes, so identification and calibration scores stay the same. "
            "The `map_only` baseline collapses the belief after every observation.", "",
        ])
    return "\n".join(lines)


def _verified_body(path):
    body, marker, footer = path.read_text(encoding="utf8").rpartition("\n<!-- sha256: ")
    if not marker or footer.strip() != sha256(body.encode()).hexdigest() + " -->":
        raise ValueError("results changed or unsigned, regenerate with bbx eval --all")
    return body


def run_eval(n_worlds: int = 50, budget: int = 8, seed: int = 0,
             out: str | Path = "docs/RESULTS.md", *, all_models: bool = False,
             domain: str = "board") -> str:
    """Generate both domains with --all, or refresh just the resistor section."""
    if n_worlds < 1 or budget < 1 or seed < 0:
        raise ValueError("expected positive world count and budget, nonnegative seed")
    path = Path(out)
    if domain == "resistors":
        existing = _verified_body(path) if path.exists() and path.stat().st_size else ""
        # A board-only report already ends with the oracle. Remove that footer
        # before appending the refreshed circuit section and one new oracle.
        report = existing.partition("## Resistors")[0].partition("## optimal-policy oracle")[0].rstrip()
    elif domain == "board":
        report = _evaluate(n_worlds, budget, seed, all_models)
    else:
        raise ValueError(f"unknown domain: {domain}")
    if domain == "resistors" or all_models:
        circuit = _evaluate(n_worlds, budget, seed, all_models, resistors=True)
        report = (report.rstrip() + "\n\n" if report else "") + circuit
    report = report.rstrip() + "\n\n" + oracle_results_section()
    report += f"\n<!-- sha256: {sha256(report.encode()).hexdigest()} -->\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(report, encoding="utf8")
    return report


def _numbers(text):
    # Exclude digits inside names such as top1_acc and rung IDs such as R-13.
    return re.findall(r"(?<![\w-])-?\d+(?:\.\d+)?(?!\w)", text)


def _rows(text):
    rows = {}
    for line in text.splitlines():
        if line.startswith("| "):
            key, *cells = [s.strip() for s in line.strip("|").split("|")]
            if key in rows:
                raise ValueError(f"duplicate row {key}")
            rows[key] = cells
    return rows


def _compare(label, quoted, expected):
    if len(quoted) != len(expected):
        raise ValueError(f"{label}: expected {len(expected)} values, found {len(quoted)}")
    for value, source in zip(quoted, expected, strict=True):
        # The brief rounds some bootstrap endpoints to two places.
        number = Decimal(value)
        if Decimal(source).quantize(number) != number:
            raise ValueError(f"{label}: quoted {value}, generated {source}")


def check_report(brief: Path, results: Path) -> None:
    """Check the complete release report and published claims at quoted precision."""
    body = _verified_body(results)
    section = brief.read_text(encoding="utf8").partition("## Evidence")[2].split("\n## ", 1)[0]
    claims = _rows(section)
    table = _rows(body)
    required_sections = ("change", "surrogate", "cost / value of information",
                         "amortised posterior", "Forecast ablations", "Resistors",
                         "optimal-policy oracle")
    for section_name in required_sections:
        if body.count(f"## {section_name}\n") != 1:
            raise ValueError(f"expected one {section_name} section in the full report")
    required_rows = (*BASELINES, "random_map_forecast", "eig_map_forecast")
    for row_name in required_rows:
        if row_name not in table or f"resistors/{row_name}" not in table:
            raise ValueError(f"missing board or resistor row {row_name}")
    if "probes_to_decision" not in table or "seed" not in table:
        raise ValueError("missing decision or oracle row")
    config = re.search(r"seed=(\d+)  N=(\d+)  B=(\d+)", body)
    resistor_config = re.search(r"seed=(\d+)  N=(\d+) episodes  B=(\d+)",
                                body.partition("## Resistors")[2])
    bootstrap = re.search(r"(\d+)% bootstrap intervals \(([\d,]+) resamples\)", body)
    rate = re.search(r"identifiability_rate = (.+)", body)
    if not (config and bootstrap and rate and resistor_config):
        raise ValueError("missing run metadata or identifiability rate")
    if resistor_config.groups() != config.groups():
        raise ValueError("resistor section seed, N, or budget differs from the board run")
    header = section.partition("Source:")[2].partition("| Claim")[0]
    _compare("protocol", _numbers(re.sub(r"(?<=\d) (?=\d{3})", "", header)),
             [*config.groups(), bootstrap[1], bootstrap[2].replace(",", "")])
    try:
        if tuple(table["baseline"]) != METRICS:
            raise ValueError("unexpected metric columns")
        eig, random, point = ([_numbers(cell) for cell in table[key]]
                              for key in ("eig", "random", "map_only"))
        expected = {
            "C1": [*eig[0], *random[0], config[3], eig[1][0], random[1][0],
                   eig[2][0], random[2][0]],
            "C2": [eig[3][0], *point[3], eig[4][0], *point[4], eig[5][0], point[5][0]],
            "C3": _numbers(rate[1]),
        }
        for key, values in expected.items():
            _compare(key, _numbers(claims[key][1]), values)
        # The original C4 cell is a placeholder. Check named metrics when quoted.
        change = dict(zip(table["change scenario"], table["change vs control"], strict=True))
        cell = claims["C4"][1]
        labels = re.findall(r"\b(?:detected_rate|change_latency|recovery_probes|false_alarm_rate)\b", cell)
        if len(labels) != 4 or set(labels) != set(change):
            raise ValueError("C4 must quote detected_rate, change_latency, recovery_probes, and false_alarm_rate exactly once")
        _compare("C4", _numbers(cell), [change[name] for name in labels])
    except (KeyError, IndexError, ArithmeticError) as exc:
        raise ValueError(f"missing or malformed evidence: {exc}") from exc


def _standalone_cost_eval(n_worlds, budget, seed):
    family = enumerate_family()
    sim = BoardSimulator()
    probes = ProbeSpace().probes()
    grid = sim.simulate_grid(family, probes)
    prior = _candidate_belief(grid, probes)
    groups = equivalence_classes(prior.worlds, probes, prior.predictor)
    classes = {family[i]: group for group in groups for i in group}
    return _cost_evaluation(n_worlds, budget, seed, family, sim, probes, prior, classes)


def refresh_cost_report(
    path: str | Path = "docs/RESULTS.md",
    n_worlds: int = 1000, budget: int = 8, seed: int = 0,
) -> str:
    """Regenerate just the R-62 cost rows in an already signed report, then re-sign."""
    path = Path(path)
    text = path.read_text(encoding="utf8")
    body, marker, footer = text.rpartition("\n<!-- sha256: ")
    if not marker or footer.strip() != sha256(body.encode()).hexdigest() + " -->":
        raise ValueError("results changed or unsigned, regenerate with bbx eval --all")
    rows = _rows(body)
    mean_decision = float(rows["probes_to_decision"][0])
    cost_eval = _standalone_cost_eval(n_worlds, budget, seed)
    replacement = "\n".join(_cost_lines(n_worlds, budget, seed, mean_decision, cost_eval))
    start = body.index("## cost / value of information\n")
    next_marker = body.find("\n## ", start + len("## cost / value of information\n"))
    if next_marker == -1:
        next_marker = len(body)
    new_body = body[:start] + replacement + body[next_marker:]
    new_text = new_body + f"\n<!-- sha256: {sha256(new_body.encode()).hexdigest()} -->\n"
    path.write_text(new_text, encoding="utf8")
    return new_text
