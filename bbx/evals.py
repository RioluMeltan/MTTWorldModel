"""Paired, seeded evaluation over the full public family."""

from dataclasses import replace
from pathlib import Path

import numpy as np

from . import __version__
from .belief import ExactBelief, complete_counterfactual, predict_counterfactual
from .contracts import ProbeSpace, Selection
from .family import FamilyConfig, enumerate_family, sample_family
from .identify import equivalence_classes
from .loop import _candidate_belief, run_episode
from .metrics import episode_metrics, expected_calibration_error
from .selectors import ExpectedInfoGainSelector, MaxDisagreementSelector, RandomSelector
from .sim import BoardSimulator

METRICS = ("probes_to_identify", "solved@B", "top1_acc", "cf_rmse_x",
           "cf_rmse_speed", "cf_coverage", "ece")
BASELINES = ("random", "fixed", "map_only", "disagreement", "eig")


class FixedSelector:
    name = "fixed"

    def __init__(self):
        self.index = 0

    def select(self, belief, probes, sensor, predictor):
        selection = Selection(probes[self.index % len(probes)], {"index": self.index})
        self.index += 1
        return selection


class _SharedEIG:
    """Reuse the identical first decision and omit zero-mass rows only for scoring."""

    name = "eig"

    def __init__(self, prior):
        self.prior = prior
        self.first = None
        self.selector = ExpectedInfoGainSelector()

    def select(self, belief, probes, sensor, predictor):
        if belief is self.prior:
            if self.first is None:
                self.first = self.selector.select(belief, probes, sensor, predictor)
            return self.first
        weights = belief.posterior()
        active = np.flatnonzero(weights)
        view = ExactBelief([belief.worlds[i] for i in active], predictor, np.log(weights[active]))
        return self.selector.select(view, probes, sensor, predictor)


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


def _score(trace, prior, held, simulator, hidden, true_class):
    # Commit all predictions before querying judge outcomes. Evaluation-only metadata
    # stays on this local copy and never enters a selector or a replay endpoint.
    row = trace.meta["posteriors"][-1]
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


def run_eval(n_worlds: int = 50, budget: int = 8, seed: int = 0,
             out: str | Path = "docs/RESULTS.md") -> str:
    """Write the paired comparison with percentile intervals bootstrapped by world."""
    if n_worlds < 1 or budget < 1 or seed < 0:
        raise ValueError("expected positive world count and budget, nonnegative seed")
    hidden_worlds = sample_family(n_worlds, rng=np.random.default_rng((seed, 0)))
    family = enumerate_family()
    sim = BoardSimulator()
    probes = ProbeSpace().probes()
    prior = _candidate_belief(sim.simulate_grid(family, probes), probes)
    groups = equivalence_classes(prior.worlds, probes, prior.predictor)
    classes = {family[i]: group for group in groups for i in group}
    eig = _SharedEIG(prior)
    scores = {name: [] for name in BASELINES}
    for i, hidden in enumerate(hidden_worlds):
        selectors = {
            "random": RandomSelector(int(np.random.SeedSequence((seed, i, 1)).generate_state(1)[0])),
            "fixed": FixedSelector(), "map_only": eig,
            "disagreement": MaxDisagreementSelector(), "eig": eig,
        }
        traces = {
            name: run_episode(hidden, sim, selector, family=family, prior=prior,
                              budget=budget, seed=seed, episode_index=i,
                              scenario="eval", map_only=name == "map_only")
            for name, selector in selectors.items()
        }
        held = held_out(traces.values(), probes, np.random.default_rng((seed, i, 2)))
        for name, trace in traces.items():
            scores[name].append(_score(trace, prior, held, sim, hidden, classes[hidden]))

    lines = [
        "# BLACK BOX evaluation", "",
        f"seed={seed}  N={n_worlds}  B={budget}  bbx={__version__}  worlds={len(family)}",
        "", f"Family configuration `{FamilyConfig()}`", "",
        "Means over worlds with paired 95% bootstrap intervals (1,000 resamples). "
        "ECE uses all worlds and is recomputed per resample.", "",
        "| baseline | " + " | ".join(METRICS) + " |",
        "|" + "---|" * (1 + len(METRICS)),
    ]
    draws = np.random.default_rng((seed, 3)).integers(n_worlds, size=(1000, n_worlds))
    for name, rows in scores.items():
        data = np.asarray(rows, dtype=float)
        samples = np.array([_summary(data[d]) for d in draws])
        lines.append(f"| {name} | {_cells(_summary(data), samples)} |")
    ambiguous = np.array([len(classes[w]) > 1 for w in hidden_worlds])
    rate = _cells([ambiguous.mean()], ambiguous[draws].mean(axis=1, keepdims=True))
    lines.extend([
        "", f"identifiability_rate = {rate}", "",
        "MAP-only uses EIG and collapses to its MAP after each observation. "
        "Fixed cycles through the public probe order.", "",
        "Each world uses 20 shared unseen probes, repeating shuffled cycles when necessary. "
        "RMSE is normalized by board width or launch speed. Coverage averages the "
        "marginal 90% intervals across all three noiseless channels.", "",
    ])
    report = "\n".join(lines)
    path = Path(out)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(report, encoding="utf8")
    return report
