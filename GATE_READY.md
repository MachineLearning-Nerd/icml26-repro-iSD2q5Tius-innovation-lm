# Gate readiness — innovation audit

This repository is ready only for a conservative, documentation-level gate.

## Required conditions

- outputs/verdict.json contains all six expected claim records.
- Every finite status matches the source verdict.
- Six of six finite diagnostics and zero of six paper claims are recorded.
- The scoped evidence manifest records 10/12 supported points.
- overall_status remains INCONCLUSIVE.
- current_score_claim is false and publication_allowed is false.
- verify_final.py passes locally and in a fresh clone.

publication_gate_passed means that the documentation metadata is internally
consistent. It does not mean that the paper's conditional framework, proofs, or
empirical experiments have been reproduced.
