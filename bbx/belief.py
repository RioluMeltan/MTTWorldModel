"""Posterior over candidate worlds. Owner: opencode seat O. Rungs R-03, R-16, R-18."""

from __future__ import annotations

from typing import Sequence

import numpy as np

from .contracts import Observation, Predictor, Probe, SensorConfig, WorldSpec

_Z90 = 1.6448536269514722  # standard-normal 95th percentile -> equal-tailed 90% interval


def _entropy_bits(probs: np.ndarray) -> float:
    """Shannon entropy in bits, with 0 * log2(0) = 0."""
    nz = probs > 0.0
    if not np.any(nz):
        return 0.0
    return float(-np.sum(probs[nz] * np.log2(probs[nz])))


class ExactBelief:
    """Belief over an enumerated candidate set (satisfies contracts.Belief).

    R-03. Likelihood: product of independent normals on the observed channels of the
    noiseless prediction, using SensorConfig.sigma() and SensorConfig.mask().
    Timeout observations are compared through their 3-vector encoding.
    """

    def __init__(
        self,
        worlds: Sequence[WorldSpec],
        predictor: Predictor,
        log_prior: np.ndarray | None = None,
    ) -> None:
        self.worlds: Sequence[WorldSpec] = tuple(worlds)
        self.predictor = predictor
        n = len(self.worlds)
        if log_prior is None:
            log_weights = np.zeros(n, dtype=np.float64)
        else:
            log_weights = np.asarray(log_prior, dtype=np.float64).copy()
            if log_weights.shape != (n,):
                raise ValueError(f"log_prior shape {log_weights.shape} != ({n},)")
        if n == 0:
            raise ValueError("ExactBelief requires at least one world")
        max_lw = float(np.max(log_weights))
        if not np.isfinite(max_lw):
            raise ValueError("log_prior must have finite weights")
        self._log_weights = log_weights - max_lw

    def posterior(self) -> np.ndarray:
        """Normalised posterior over the candidate worlds (sums to 1)."""
        max_lw = float(np.max(self._log_weights))
        weights = np.exp(self._log_weights - max_lw)
        return weights / float(np.sum(weights))

    def entropy(self) -> float:
        """Posterior Shannon entropy in bits (log2)."""
        return _entropy_bits(self.posterior())

    def update(self, probe: Probe, obs: Observation, sensor: SensorConfig) -> "ExactBelief":
        """Return a new belief with the Gaussian log-likelihood on masked channels added."""
        n = len(self.worlds)
        raw = np.asarray(self.predictor(self.worlds, [probe]), dtype=np.float64)
        if raw.shape != (n, 1, 3):
            raise ValueError(f"predictor returned shape {raw.shape}, expected {(n, 1, 3)}")
        predicted = raw[:, 0, :]

        mask = sensor.mask()
        sigma = sensor.sigma()[mask]
        obs_vec = obs.vector()
        residuals = (predicted[:, mask] - obs_vec[mask][None, :]) / sigma[None, :]
        # Drop the Gaussian normalisation constant, which is world-independent.
        log_likelihood = -0.5 * np.sum(residuals * residuals, axis=1)

        new_log_weights = self._log_weights + log_likelihood
        return ExactBelief(self.worlds, self.predictor, log_prior=new_log_weights)

    def map_index(self) -> int:
        """Index of the maximum a posteriori world."""
        return int(np.argmax(self._log_weights))


def predict_counterfactual(
    belief,
    probe: Probe,
    predictor: Predictor,
    sensor: SensorConfig | None = None,
) -> dict:
    """Commit a posterior-predictive mean and 90% interval for an unexecuted probe. R-10.

    Uses only the belief posterior and `predictor`, never the hidden world or simulator,
    so the record can be created before the probe is simulated. For each channel c:

        mean_c = sum_i p_i * pred_i,c
        half_c = 1.6448536269514722 * sqrt(sum_i p_i*(pred_i,c - mean_c)^2 + sigma_c^2)

    where ``sigma_c`` is zero on channels the sensor does not observe (and comes from
    ``sensor.sigma()`` on observed channels). Returns a JSON-serialisable dict with
    ``probe`` (dict), ``mean`` (3 floats), ``interval`` (3 x [lo, hi] floats), and
    ``level`` = 0.9.
    """
    sensor = sensor or SensorConfig()
    worlds = belief.worlds
    n_worlds = len(worlds)
    raw = np.asarray(predictor(worlds, [probe]), dtype=np.float64)
    if raw.shape != (n_worlds, 1, 3):
        raise ValueError(f"predictor returned shape {raw.shape}, expected {(n_worlds, 1, 3)}")
    predictions = raw[:, 0, :]  # (W, 3)

    weights = np.asarray(belief.posterior(), dtype=np.float64)
    if weights.shape != (n_worlds,):
        raise ValueError(f"posterior shape {weights.shape} != ({n_worlds},)")
    mean = weights @ predictions
    centred = predictions - mean[None, :]
    var_world = weights @ (centred * centred)
    noise_var = np.where(sensor.mask(), sensor.sigma() ** 2, 0.0)
    half = _Z90 * np.sqrt(np.maximum(var_world + noise_var, 0.0))
    interval = [
        [float(mean[c] - half[c]), float(mean[c] + half[c])]
        for c in range(3)
    ]
    return {
        "probe": probe.to_dict(),
        "mean": [float(v) for v in mean],
        "interval": interval,
        "level": 0.9,
    }


def complete_counterfactual(prediction: dict, actual: Observation | Sequence[float] | np.ndarray) -> dict:
    """Return a copy of a committed counterfactual with the observed actual vector added."""
    if isinstance(actual, Observation):
        actual_vec = actual.vector()
    else:
        actual_vec = np.asarray(actual, dtype=np.float64)
        if actual_vec.shape != (3,):
            raise ValueError(f"actual must be a 3-vector, got shape {actual_vec.shape}")
    record = dict(prediction)
    record["actual"] = [float(v) for v in actual_vec]
    return record
