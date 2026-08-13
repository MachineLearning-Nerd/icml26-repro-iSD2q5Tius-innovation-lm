# Status — icml26-innovation-hallucination

**Paper:** Innovation: An Almost Characterization of Hallucination
**Reference:** arXiv:2605.26808 v1 (2026-05-26)
**Authors:** Nishant P. Das, Piyush Srivastava
**Collection anchor:** iSD2q5Tius

## Result

**Overall: INCONCLUSIVE**

| Evidence unit | Result |
|---|---|
| Finite deterministic proxies | 6/6 passed |
| Paper-level claims independently verified | 0/6 |
| C1–C6 | special finite constructions only |
| Section 5 empirical exploration | NOT_REPRODUCED |

The previous 6/6 VERIFIED wording was corrected because the old verifier
tested special distributions, used generous checks, and did not implement the
paper's conditional posterior framework.

## Re-run

~~~bash
python3 -m py_compile repro/src/innovation.py repro/src/verify_innovation.py repro/src/finalize_gate.py
python3 repro/src/verify_innovation.py
python3 repro/src/finalize_gate.py
~~~

## Not reproduced

General K-sparsity and Regular Facts proofs, arbitrary posterior
meta-distributions, nonzero-miscalibration cases, n-gram training, semantic
innovation, human/model-judge experiments, and the paper's generated outputs
are outside this finite audit.
