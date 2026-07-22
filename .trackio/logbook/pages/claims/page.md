# Claims


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_f534232b3af1", "created_at": "2026-07-22T23:24:22+00:00", "title": "Claims to reproduce"}
-->
## Claims to reproduce

1. The paper defines innovation (Definition 3.1) as a language model assigning nonzero probability mass to statements not present in the training data, and shows via Observation 3.2 that hallucinating with positive probability implies the model innovates (Section 3).
2. Theorem 3.3 shows that under K-Sparsity and Regular Facts assumptions, if the innovation mass g(U) > 0, the probability a model hallucinates is at least 1 - K/|U| (Theorem 3.3).
3. Proposition 3.4 shows that a calibrated model with any positive missing probability mass necessarily innovates (Proposition 3.4).
4. Theorem 4.1 gives a Markov-style bound showing the hallucination rate satisfies g(H) ≥ g(U)(1 - K/(δ|U|)) with probability at least 1-δ (Theorem 4.1).
5. Theorem 4.2 establishes a high-confidence bound where, with probability at least 1 - K/|U|, the hallucination rate satisfies g(H) ≥ g(U)/(K+1) (Theorem 4.2).
6. Proposition 4.3 lower-bounds the innovation rate by g(U) ≥ p(U)/(K+1) minus a miscalibration distance term, linking missing probability mass to innovation (Proposition 4.3).
