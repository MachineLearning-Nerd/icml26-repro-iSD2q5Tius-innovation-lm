"""Small finite objects for an independent audit of arXiv 2605.26808."""
from __future__ import annotations

import numpy as np


class FactModel:
    """A finite distribution with known, unseen, and hallucination mass."""

    def __init__(self, U_size, K, g_U, g_H, rng=None):
        if not 0 < K < U_size:
            raise ValueError("K must be between zero and U_size")
        if g_U < 0 or g_H < 0 or g_U + g_H > 1:
            raise ValueError("masses must be nonnegative and sum to at most one")
        self.U_size = U_size
        self.K = K
        self.g_U = float(g_U)
        self.g_H = float(g_H)
        self.rng = rng or np.random.default_rng()
        self.p_known = 1.0 - self.g_U - self.g_H

    def sample(self, n=1):
        """Draw labels from the finite known/unseen/hallucination model."""
        labels = []
        for _ in range(n):
            draw = self.rng.random()
            if draw < self.p_known:
                labels.append("known")
            elif draw < self.p_known + self.g_U:
                labels.append("unseen")
            else:
                labels.append("hallucination")
        return labels

    def hallucination_rate(self, n=10000):
        return sum(label == "hallucination" for label in self.sample(n)) / n

    def innovation_rate(self, n=10000):
        return sum(label == "unseen" for label in self.sample(n)) / n


def regular_world_hallucination_mass(g_U, U_size, K, rng=None):
    """Sample a finite regular-facts world and return g(H) for uniform g on U.

    The predictive model assigns total mass g_U uniformly to U. The world
    marks K unseen statements as factual, so the remaining unseen statements
    are hallucinations. This is a finite proxy for the posterior regular-facts
    argument, not a language-model or meta-distribution implementation.
    """
    if not 0 < K <= U_size:
        raise ValueError("K must be in [1, U_size]")
    rng = rng or np.random.default_rng()
    factual_unseen = rng.choice(U_size, size=K, replace=False)
    factual_mass = g_U * len(factual_unseen) / U_size
    return float(g_U - factual_mass)


def calibrated_missing_mass(p_missing):
    """Return a finite calibrated construction with missing mass p_missing."""
    if not 0 < p_missing <= 1:
        raise ValueError("p_missing must be in (0, 1]")
    return {"p_U": float(p_missing), "g_U": float(p_missing), "tv_error": 0.0}
