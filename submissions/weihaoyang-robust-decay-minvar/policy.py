"""Monthly long-only minimum variance with a robust, recent covariance estimate."""

import numpy as np

from rl.bench.policies.baselines import equal_weights, min_variance_weights, new_period, trailing_window
from rl.bench.policy import Policy


class RobustDecayMinVariance(Policy):
    """Use one fixed 126-session window and a 42-session half-life."""

    def act(self, view):
        if view.weights.sum() > 1e-12 and not new_period(view.history.dates, "monthly"):
            return None

        closes, eligible = trailing_window(view, 127)
        if eligible.sum() < 2:
            return equal_weights(eligible if eligible.any() else view.listed)

        returns = np.diff(np.log(closes[:, eligible]), axis=0)
        center = np.median(returns, axis=0)
        mad = np.median(np.abs(returns - center), axis=0)
        limits = 5 * np.where(mad > 0, 1.4826 * mad, returns.std(axis=0))
        robust = np.clip(returns, center - limits, center + limits)

        age = np.arange(len(robust) - 1, -1, -1)
        importance = np.exp2(-age / 42)
        importance /= importance.sum()
        centered = robust - importance @ robust
        covariance = (centered.T * importance) @ centered
        covariance = 0.8 * covariance + 0.2 * np.diag(np.diag(covariance))

        targets = np.zeros(len(view.tickers))
        targets[eligible] = 0.9 * min_variance_weights(covariance) + 0.1 / eligible.sum()
        return targets
