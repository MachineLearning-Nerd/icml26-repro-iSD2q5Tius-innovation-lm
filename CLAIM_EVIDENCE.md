# Claim-to-evidence contract

This ledger keeps finite special constructions separate from the paper's
general probabilistic framework and empirical studies. Every paper claim is
currently paper_claim_verified: false.

| ID | Paper claim | Producer | Committed evidence | Status |
|---|---|---|---|---|
| C1 | Definition 3.1 and Observation 3.2 | repro/src/verify_innovation.py:claim_c1 | outputs/verdict.json:claims.C1_innovation_definition | FINITE_INNOVATION_DEFINITION_PROXY |
| C2 | Theorem 3.3, innovation implies hallucination with high probability | repro/src/verify_innovation.py:claim_c2 | outputs/verdict.json:claims.C2_innovation_implies_hallucination | FINITE_REGULAR_FACTS_PROBABILITY_PROXY |
| C3 | Proposition 3.4, calibration plus missing mass implies innovation | repro/src/verify_innovation.py:claim_c3 | outputs/verdict.json:claims.C3_calibration_missing_mass | FINITE_CALIBRATION_CONSTRUCTION_PROXY |
| C4 | Theorem 4.1, Markov-style hallucination lower bound | repro/src/verify_innovation.py:claim_c4 | outputs/verdict.json:claims.C4_markov_bound | FINITE_MARKOV_BOUND_PROXY |
| C5 | Theorem 4.2, high-confidence lower bound | repro/src/verify_innovation.py:claim_c5 | outputs/verdict.json:claims.C5_high_confidence_bound | FINITE_HIGH_CONFIDENCE_BOUND_PROXY |
| C6 | Proposition 4.3, missing mass lower-bounds innovation | repro/src/verify_innovation.py:claim_c6 | outputs/verdict.json:claims.C6_missing_mass_innovation | FINITE_MISSING_MASS_ALGEBRA_PROXY |

## Interpretation

Each finite status reports a local condition in a deliberately small
construction. It does not prove the corresponding theorem for arbitrary
posterior worlds or model distributions, and it does not reproduce the paper's
n-gram, semantic, or human/model-judge experiments.
