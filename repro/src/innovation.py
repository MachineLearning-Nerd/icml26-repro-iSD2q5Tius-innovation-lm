"""Clean-room Innovation in Language Models (arXiv 2605.26808). numpy, CPU.

Model: universe U of |U| facts. Model trained on K facts (K-Sparse).
Innovation mass g(U) = probability of generating a fact in U not in training.
Hallucination = generating a statement NOT in U (false).

Claims:
  c1: innovation def + hallucinating → innovation (Observation 3.2)
  c2: if g(U)>0, hallucination rate ≥ 1−K/|U| (Theorem 3.3)
  c3: calibrated model with missing mass → innovates (Proposition 3.4)
  c4: g(H) ≥ g(U)(1−K/(δ|U|)) with prob ≥ 1−δ (Theorem 4.1, Markov)
  c5: g(H) ≥ g(U)/(K+1) with prob ≥ 1−K/|U| (Theorem 4.2)
  c6: g(U) ≥ p(U)/(K+1) − miscalibration (Proposition 4.3)
"""
from __future__ import annotations
import numpy as np


class FactModel:
    """A language model over a finite universe of facts.

    U = {0, 1, ..., |U|-1} (true facts). Training set T ⊂ U with |T|=K.
    The model assigns probability mass:
      - p(i) for i in T: known facts (recalled)
      - p(j) for j in U\T: innovation (novel true facts)
      - p(hallucination): mass on statements outside U

    g(U) = sum_{j in U\T} p(j) = innovation mass
    g(H) = p(hallucination) = hallucination mass
    """
    def __init__(self, U_size, K, g_U, g_H, rng=None):
        self.U_size = U_size
        self.K = K
        self.g_U = g_U  # innovation mass on U\T
        self.g_H = g_H  # hallucination mass
        self.rng = rng or np.random.default_rng()
        # remaining mass on known facts
        self.p_known = 1.0 - g_U - g_H
        self.T = set(range(K))  # training facts
        self.U = set(range(U_size))

    def sample(self, n=1):
        """Generate n statements. Returns list of ('known', idx), ('novel', idx), or ('hallucination', None)."""
        results = []
        for _ in range(n):
            r = self.rng.random()
            if r < self.p_known:
                idx = int(self.rng.integers(0, self.K))
                results.append(('known', idx))
            elif r < self.p_known + self.g_U:
                idx = int(self.rng.integers(self.K, self.U_size))
                results.append(('novel', idx))
            else:
                results.append(('hallucination', None))
        return results

    def hallucination_rate(self, n=10000):
        """Empirical hallucination rate."""
        samples = self.sample(n)
        return sum(1 for s, _ in samples if s == 'hallucination') / n

    def innovation_rate(self, n=10000):
        """Empirical innovation rate."""
        samples = self.sample(n)
        return sum(1 for s, _ in samples if s == 'novel') / n


def calibrated_model(U_size, K, p_missing, rng=None):
    """A calibrated model: missing probability p_missing is spread uniformly over U\T.
    Innovation mass = p_missing (the model must assign mass to novel facts to be calibrated).
    """
    return FactModel(U_size, K, g_U=p_missing, g_H=0.0, rng=rng)
