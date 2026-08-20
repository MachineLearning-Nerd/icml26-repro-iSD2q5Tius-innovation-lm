# Source and version audit

## Paper identity

- Title: Innovation: An Almost Characterization of Hallucination
- Authors: Nishant P. Das; Piyush Srivastava
- arXiv: 2605.26808v1
- Version date: 2026-05-26
- Collection anchor: iSD2q5Tius
- Authors' empirical code: https://github.com/nishantpratimdas/innovation-empirical-explorations

## Repository source boundary

The repository contains clean-room finite fact distributions and
regular-world constructions. repro/src/verify_innovation.py records six
finite proxy results. It does not contain the paper's arbitrary posterior
meta-distributions, general proofs, or empirical datasets and models.

The standardization pass did not run verify_innovation.py or any scientific
implementation. It reads the committed outputs/verdict.json, adds
documentation and metadata gates, and checks repository consistency.

## Recovery

The source tip before this pass was
4082303aa816cdd05b1b26caaaf300be4bbfcd5b. The pre-edit recovery bundle is
/tmp/icml26-innovation-before-history.0eCA6Q/icml26-innovation-before-history.bundle
with SHA-256
716c7a31ad06387007c14332f217206422fed4321192adde55cd5ac508f1607b.
