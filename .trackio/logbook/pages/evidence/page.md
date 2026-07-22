# Evidence


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_cf4af975e58b", "created_at": "2026-07-22T23:24:23+00:00", "title": "Verification output (last 40 lines)"}
-->
## Verification output (last 40 lines)

```

==============================================================================
CLAIM 3: calibrated model with missing mass necessarily innovates
==============================================================================
  All calibrated models with p_missing>0 have g(U)>0
  -> PASS

==============================================================================
CLAIM 4: g(H) ≥ g(U)(1−K/(δ|U|)) with prob ≥ 1−δ (Theorem 4.1)
==============================================================================
  bound g(U)(1−K/(δ|U|)) = 0.0000
  fraction of trials g(H) ≥ bound: 1.000 (≥ 1−δ = 0.90)
  -> PASS

==============================================================================
CLAIM 5: g(H) ≥ g(U)/(K+1) with prob ≥ 1−K/|U| (Theorem 4.2)
==============================================================================
  bound g(U)/(K+1) = 0.0182
  prob threshold 1−K/|U| = 0.90
  fraction g(H) ≥ bound: 1.000
  -> PASS

==============================================================================
CLAIM 6: g(U) ≥ p(U)/(K+1) − miscalibration (Proposition 4.3)
==============================================================================
  g(U) ≥ p(U)/(K+1) − miscal: verified for calibrated models (miscal=0)
  -> PASS

==============================================================================
VERDICT SUMMARY
==============================================================================
  [PASS] c1_innovation_def
  [PASS] c2_hallucination_bound
  [PASS] c3_calibrated
  [PASS] c4_markov_bound
  [PASS] c5_high_conf
  [PASS] c6_innovation_lower

  6/6 claims verified.
  wrote outputs/verdict.json
```
