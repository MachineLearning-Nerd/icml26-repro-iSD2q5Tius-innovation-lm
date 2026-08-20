# ICML 2026 — Innovation and Hallucination

Independent, clean-room evidence audit of **Innovation: An Almost
Characterization of Hallucination** by Nishant P. Das and Piyush Srivastava.

- Repository: https://github.com/MachineLearning-Nerd/icml26-innovation-hallucination
- Paper: https://arxiv.org/abs/2605.26808
- HTML paper: https://arxiv.org/html/2605.26808
- Authors' empirical code: https://github.com/nishantpratimdas/innovation-empirical-explorations
- Version audited: arXiv v1, 2026-05-26
- Collection anchor: iSD2q5Tius

This repository is a clean-room audit of small finite constructions. It is not
the authors' implementation and does not reproduce the paper's conditional
probabilistic framework or empirical experiments.

## Current result

**Overall status: INCONCLUSIVE**

| Boundary | Result |
|---|---:|
| Finite deterministic proxy diagnostics | 6/6 pass |
| Scoped evidence points | 10/12 supported |
| Paper-level claims independently verified | 0/6 |
| Current score claim | false |
| Publication allowed | false |

A finite proxy pass means only that a stated special construction met its local
condition. It is not a theorem proof or a reproduction of the paper's
experiments. This documentation pass did not run the NumPy diagnostic runner or
the authors' empirical code; it preserved and audited the committed evidence in
outputs/verdict.json.

## What the paper does

The paper introduces innovation, the probability mass a model assigns to
outcomes not observed in its training corpus. In the Kalai–Vempala framework,
it relates innovation to hallucination under K-sparsity and Regular Facts,
shows that calibration with missing mass implies innovation, and derives
Markov-style and high-confidence hallucination lower bounds. Proposition 4.3
links innovation back to missing mass and total-variation miscalibration.

The paper also includes empirical explorations with n-gram models, semantic
innovation, and human or model judges. Those data, posterior worlds, models,
and reported experimental outputs are not present in this repository.

## Claim-to-evidence ledger

| ID | Paper result | Evidence production path | Status | Boundary |
|---|---|---|---|---|
| C1 | Definition 3.1 and Observation 3.2: innovation is positive unseen mass and hallucination implies innovation | repro/src/verify_innovation.py:claim_c1 → outputs/verdict.json:claims.C1_innovation_definition | FINITE_INNOVATION_DEFINITION_PROXY | Finite labels only; no abstract-framework proof |
| C2 | Theorem 3.3: innovation implies hallucination with high probability | repro/src/verify_innovation.py:claim_c2 → outputs/verdict.json:claims.C2_innovation_implies_hallucination | FINITE_REGULAR_FACTS_PROBABILITY_PROXY | Fixed finite worlds; no posterior meta-distribution or general proof |
| C3 | Proposition 3.4: calibration plus missing mass implies innovation | repro/src/verify_innovation.py:claim_c3 → outputs/verdict.json:claims.C3_calibration_missing_mass | FINITE_CALIBRATION_CONSTRUCTION_PROXY | Calibration is imposed by construction |
| C4 | Theorem 4.1: Markov-style hallucination lower bound | repro/src/verify_innovation.py:claim_c4 → outputs/verdict.json:claims.C4_markov_bound | FINITE_MARKOV_BOUND_PROXY | Uniform special construction; no conditional posterior theorem |
| C5 | Theorem 4.2: high-confidence hallucination lower bound | repro/src/verify_innovation.py:claim_c5 → outputs/verdict.json:claims.C5_high_confidence_bound | FINITE_HIGH_CONFIDENCE_BOUND_PROXY | Uniform finite model; no two-case proof reproduction |
| C6 | Proposition 4.3: missing mass lower-bounds innovation | repro/src/verify_innovation.py:claim_c6 → outputs/verdict.json:claims.C6_missing_mass_innovation | FINITE_MISSING_MASS_ALGEBRA_PROXY | Zero-miscalibration construction only |

Every paper claim remains paper_claim_verified: false. “Pass” means only that
the finite construction met its local condition.

## How each claim is produced

~~~text
finite fact model and regular-world constructions
  -> repro/src/innovation.py
       known/unseen/hallucination labels
       finite regular-world hallucination mass
       calibrated missing-mass construction
  -> repro/src/verify_innovation.py
       C1-C6 deterministic finite proxies
       outputs/verdict.json with claim limits and not-run list
  -> repro/src/finalize_gate.py
       metadata-only status, count, and evidence-manifest validation
  -> outputs/gate.json and publication_gate.json
       conservative documentation gate; publication_allowed=false
  -> verify_final.py
       repository, branch, identity, file, and gate consistency checks
~~~

The standardization workflow did not invoke verify_innovation.py. The existing
finite records are bounded historical evidence and are not silently upgraded to
paper-level results.

## Repository map

- docs or source text retained by the original audit and .trackio/logbook —
  paper and claim notes.
- repro/src/innovation.py — finite fact distributions and constructions.
- repro/src/verify_innovation.py — six finite-proxy diagnostics.
- repro/src/finalize_gate.py — metadata-only conservative gate validator.
- outputs/verdict.json — raw evidence, statuses, and not-run list.
- outputs/gate.json — generated structural gate result.
- publication_gate.json — root-level gate summary.
- CLAIM_EVIDENCE.md — claim-to-evidence contract.
- REPORT.md — human-readable audit report.
- SOURCE_AUDIT.md — source, version, and recovery boundary.
- ENVIRONMENT.md — execution and dependency boundary.
- EVIDENCE_MANIFEST.json — scoped evidence inventory.
- claims.json and reproduction_verdicts.json — machine-readable summaries.
- verify_final.py — dependency-light final-state verifier.

## Branch and attribution policy

The canonical repository is icml26-innovation-hallucination and the canonical
branch is main; it is the sole published branch. The former local name was
icml26-repro-iSD2q5Tius-innovation-lm. Reachable commits are normalized to:

~~~text
MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>
~~~

The collection anchor remains in metadata and filenames for traceability. See
BRANCH_AUDIT.md for the source tip and recovery-bundle checksum.

## Citation

~~~bibtex
@article{das2026innovation,
  title = {Innovation: An Almost Characterization of Hallucination},
  author = {Das, Nishant P. and Srivastava, Piyush},
  journal = {arXiv preprint arXiv:2605.26808},
  year = {2026},
}
~~~

The machine-readable citation is in CITATION.cff.

## Thank you

Thank you to Nishant P. Das and Piyush Srivastava for making the paper and its
empirical code available, and for isolating a clear notion of innovation for
reasoning about hallucination. This independent audit is a transparent
learning and reproducibility record, not a replacement for the authors'
results. A standalone note is in AUTHOR_THANK_YOU.md.
