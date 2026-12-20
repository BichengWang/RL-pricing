"""Diversify by positive co-movement, then let market breadth set the cash budget."""

import numpy as np

from rl.bench.policy import Policy


def _allocation(log_returns):
    """Compute targets for assets with a complete year of daily closes."""
    # Winsorize only the risk estimate. A crash still counts in full in the trend.
    recent = log_returns[-126:]
    center = np.median(recent, axis=0)
    mad = np.median(np.abs(recent - center), axis=0)
    radius = 5 * np.maximum(1.4826 * mad, 0.002)
    robust = np.clip(recent - center, -radius, radius)
    robust -= robust.mean(axis=0)
    vol = np.maximum(np.sqrt(np.mean(robust**2, axis=0)), 0.002)

    # Similar names should not each buy a full independent slice of risk.
    # For an isolated block of k identical series, each receives 1/k credit.
    z = robust / vol
    corr = (z.T @ z) / len(z)
    np.fill_diagonal(corr, 1.0)
    credit = 1.0 / np.sum(np.maximum(corr, 0.0) ** 2, axis=1)

    # Require agreement across horizons. Bound the influence of any single trend.
    strength = np.median(
        [np.sum(log_returns[-h:], axis=0) / (vol * np.sqrt(h)) for h in (63, 126, 252)],
        axis=0,
    )
    signal = np.tanh(strength)
    # A broad retreat cuts exposure. Positive markets remain fully invested.
    breadth = np.average(signal, weights=credit)
    exposure = np.clip(0.90 + 0.60 * breadth, 0.30, 1.0)

    # Partial risk scaling avoids concentrating entirely in low-volatility assets.
    score = np.sqrt(credit / vol) * np.exp(signal)
    weights = score / score.sum()
    # Shrink toward equal weights to retain minority exposures.
    return exposure * (0.8 * weights + 0.2 / len(weights))


class BreadthBudget(Policy):
    """A deterministic, stateless policy using only current holdings and closes."""

    def act(self, view):
        close = view.history.window(253).close
        target = np.zeros(len(view.tickers))
        if len(close) < 253:
            return target
        eligible = np.all(np.isfinite(close) & (close > 0), axis=0)
        if not eligible.any():
            return target

        returns = np.diff(np.log(close[:, eligible]), axis=0)
        target[eligible] = _allocation(returns)

        # Trade only the excess above an 8% L1 band after initial entry.
        # Include the cash leg so a de-risking signal cannot hide in small trades.
        current = np.asarray(view.weights, dtype=float)
        if current.sum() == 0.0 or np.any(current[~eligible] > 0.0):
            return target
        delta = target - current
        distance = np.abs(delta).sum() + abs(delta.sum())
        if distance <= 0.08:
            return None
        return current + (1.0 - 0.08 / distance) * delta
