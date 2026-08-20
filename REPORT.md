# Innovation and Hallucination — audit report

## Executive result

This repository is a bounded, clean-room finite-proxy audit of arXiv
2605.26808v1. Its structural documentation gate passes, but the paper-level
reproduction gate remains INCONCLUSIVE:

- finite proxy diagnostics: 6/6;
- scoped evidence points: 10/12;
- paper claims independently verified: 0/6;
- current score claim: false;
- publication allowed: false.

## What is supported

The committed evidence supports finite checks for the innovation definition,
the Regular Facts probability construction, calibration with missing mass, the
Markov bound, the high-confidence bound, and the missing-mass algebra. Each is
tied to a producer function and JSON record in CLAIM_EVIDENCE.md.

## What is not supported

No general Kalai–Vempala framework proof is independently verified. The
repository does not reproduce arbitrary posterior meta-distributions,
nonzero-miscalibration Proposition 4.3 cases, or the paper's n-gram,
semantic-innovation, and human/model-judge experiments.

## Gate interpretation

outputs/gate.json and publication_gate.json report a passing structural gate
because statuses, counts, the evidence manifest, and repository files are
consistent. publication_allowed: false is intentional: this result must not
be presented as a full reproduction or as independent confirmation of the
paper's claims.
