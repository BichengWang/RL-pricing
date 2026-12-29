"""Rolling expected-utility allocation from equal-length trailing blocks."""

import numpy as np

from rl.bench.policy import Policy


class WindowUtility(Policy):
    def __init__(self, months, gamma):
        self.months = months
        self.gamma = gamma

    def reset(self):
        self.until_rebalance = 0

    def act(self, view):
        if self.until_rebalance:
            self.until_rebalance -= 1
            return None
        self.until_rebalance = 20

        # Each column is evaluated over the same complete 21-session blocks.
        prices = view.history.window(21 * self.months + 1).close[::-21]
        valid = np.all(np.isfinite(prices) & (prices > 0), axis=0)
        target = np.zeros(len(valid))
        if len(prices) < 2 or not valid.any():
            return target
        gross = prices[:-1, valid] / prices[1:, valid]

        # Multiplicative ascent for expected CRRA utility. A symmetric
        # log-weight penalty keeps small positions away from zero.
        count = gross.shape[1]
        weights = np.full(count, 1.0 / count)
        for _ in range(256):
            utility_slope = (gross @ weights) ** (-self.gamma)
            gradient = utility_slope @ gross / len(gross)
            weights = weights * gradient + 0.001 / count
            weights /= weights.sum()
        target[valid] = weights
        return target
