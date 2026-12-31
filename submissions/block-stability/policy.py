"""A deterministic trailing score and a separate short-run exposure limit."""

import numpy as np

from rl.bench.policy import Policy


class BlockStability(Policy):
    """Score reward per unit of pooled downside, then cap portfolio risk.

    Work in complete blocks counted back from each decision. Pooling half
    of the downside scale across assets prevents a single very quiet series
    from dominating. Risk is measured on the complete *portfolio*, including
    correlations. No calendar, instrument identifiers or external data.
    """

    def __init__(self, years, tilt, budget):
        self.blocks = 12 * years
        self.tilt = tilt
        self.budget = budget

    def act(self, view):
        # Weekly review; a newly funded account also acts immediately.
        if len(view.history) % 5 and np.sum(view.weights) > 0:
            return None
        prices = view.history.window(21 * self.blocks + 1).close
        active = np.all(np.isfinite(prices) & (prices > 0), axis=0)
        weights = np.zeros(len(view.tickers))
        if not np.any(active) or len(prices) < 43:
            return weights
        prices = prices[:, active]
        levels = prices[::-21][::-1]
        blocks = np.diff(np.log(levels), axis=0)

        # Semi-deviation around zero, in the same units as block returns.
        downside = np.sqrt(2 * np.mean(np.minimum(blocks, 0) ** 2, axis=0))
        scale = np.maximum(0.5 * (downside + np.median(downside)), 1e-4)
        strength = np.sqrt(12) * np.mean(blocks, axis=0) / scale
        logits = self.tilt * np.clip(strength, -2, 2)
        sleeve = np.exp(logits - np.max(logits))
        sleeve /= np.sum(sleeve)

        # Short and medium realized risk jointly limit gross exposure.
        daily = prices[-21:] / prices[-22:-1] - 1
        squared = (daily @ sleeve) ** 2
        risk = np.sqrt(126 * (np.mean(squared[-5:]) + np.mean(squared)))
        weights[active] = sleeve * min(1.0, self.budget / max(risk, 1e-8))

        # Suppress immaterial changes and trade only at the next open.
        if np.all(view.listed) and np.sum(np.abs(weights - view.weights)) < 0.06:
            return None
        return weights

