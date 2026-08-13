# ICML 2026 — Innovation and Hallucination

Independent evidence audit for **Innovation: An Almost Characterization of
Hallucination** by Nishant P. Das and Piyush Srivastava.

Audit source: [arXiv:2605.26808v1](https://arxiv.org/abs/2605.26808v1) ·
[HTML source](https://arxiv.org/html/2605.26808) ·
[authors' empirical code](https://github.com/nishantpratimdas/innovation-empirical-explorations)

This repository is a clean-room audit of small finite constructions. It is not
the authors' implementation and does not claim to reproduce the paper's
conditional probabilistic framework or empirical experiments.

## Current result

**Overall: INCONCLUSIVE**

- Finite deterministic diagnostics: **6/6 pass**
- Paper-level claims independently verified: **0/6**
- General posterior proofs and Section 5 n-gram/semantic/human-judge
  experiments: **not reproduced**

The machine-readable result is in publication_gate.json, outputs/verdict.json,
and outputs/gate.json. A finite proxy pass means only that the stated special
construction met its local condition.

## What the paper does

The paper introduces innovation, the probability mass a model assigns to
outcomes not observed in its training corpus. In the Kalai-Vempala framework,
it relates innovation to hallucination under K-sparsity and Regular Facts,
shows that calibration with missing mass implies innovation, and derives
Markov-style and high-confidence hallucination lower bounds. Proposition 4.3
links innovation back to missing mass and total-variation miscalibration.

The paper also includes empirical explorations with n-gram models, semantic
innovation, and human or model judges. Those data, posterior worlds, and
experimental models are not present in this repository.

## Claim-to-evidence ledger

| ID | Paper result | Local evidence | Status | Important gap |
|---|---|---|---|---|
| C1 | Definition 3.1 and Observation 3.2 | Finite distribution has positive unseen and hallucination mass | FINITE_INNOVATION_DEFINITION_PROXY | No abstract-framework proof reproduction |
| C2 | Theorem 3.3, innovation implies hallucination with high probability | A fixed positive-mass unseen statement is tested against finite regular worlds | FINITE_REGULAR_FACTS_PROBABILITY_PROXY | No posterior meta-distribution or general K-sparsity proof |
| C3 | Proposition 3.4, calibration plus missing mass implies innovation | Several finite calibrated constructions set g(U) = p(U) > 0 | FINITE_CALIBRATION_CONSTRUCTION_PROXY | The construction is deliberately calibrated by definition |
| C4 | Theorem 4.1, Markov-style hallucination lower bound | Uniform unseen mass and K factual unseen statements satisfy the bound for delta = 0.5 | FINITE_MARKOV_BOUND_PROXY | No conditional probability argument for arbitrary g and world distributions |
| C5 | Theorem 4.2, high-confidence lower bound | The same finite regular-world construction satisfies g(H) >= g(U)/(K+1) | FINITE_HIGH_CONFIDENCE_BOUND_PROXY | Does not reproduce the theorem’s two-case proof |
| C6 | Proposition 4.3, missing mass lower-bounds innovation | Zero-miscalibration finite constructions satisfy the arithmetic inequality | FINITE_MISSING_MASS_ALGEBRA_PROXY | No unknown p, arbitrary partition, or nonzero-miscalibration test |

None of these finite labels means that the corresponding theorem has been
independently verified.

## How evidence is produced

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
       validates six status labels and conservative counts
  -> outputs/gate.json and publication_gate.json
  -> .trackio/logbook
       human-readable claim ledger
~~~

Run from the repository root:

~~~bash
python3 -m py_compile repro/src/innovation.py repro/src/verify_innovation.py repro/src/finalize_gate.py
python3 repro/src/verify_innovation.py
python3 repro/src/finalize_gate.py
~~~

The implementation uses NumPy only and does not import the authors' empirical
code.

## Repository map

- repro/src/innovation.py — finite fact distributions and special constructions.
- repro/src/verify_innovation.py — six finite-proxy diagnostics.
- repro/src/finalize_gate.py — publication-gate validator.
- outputs/verdict.json — evidence, statuses, and limitations.
- outputs/gate.json — generated gate result.
- publication_gate.json — root-level publication summary.
- .trackio/logbook — claim-by-claim audit pages.
- GATE_READY.md — gate acceptance conditions.
- STATUS.md — concise current status.
- BRANCH_AUDIT.md — branch and attribution record.

## Branch and attribution policy

The canonical branch is main. The legacy master branch is removed after
migration. Reachable commits use the MachineLearning-Nerd GitHub no-reply
identity for both author and committer, with no Claude co-author trailer. The
collection anchor iSD2q5Tius remains in metadata and filenames for traceability.

## Citation

~~~bibtex
@article{das2026innovation,
  title = {Innovation: An Almost Characterization of Hallucination},
  author = {Das, Nishant P. and Srivastava, Piyush},
  journal = {arXiv preprint arXiv:2605.26808},
  year = {2026},
}
~~~

## Thank you

Thank you to Nishant P. Das and Piyush Srivastava for making the paper and its
empirical code available, and for isolating a clear notion of innovation for
reasoning about hallucination. This independent audit is a transparent
learning and reproducibility record, not a replacement for the authors'
results.
