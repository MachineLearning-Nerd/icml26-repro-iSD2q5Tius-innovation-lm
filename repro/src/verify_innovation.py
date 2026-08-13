"""Run bounded finite proxies for Innovation: An Almost Characterization of Hallucination."""
from __future__ import annotations

import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import innovation as I


OUT = os.path.join(os.path.dirname(__file__), "..", "..", "outputs")
os.makedirs(OUT, exist_ok=True)

PAPER = {
    "title": "Innovation: An Almost Characterization of Hallucination",
    "authors": ["Nishant P. Das", "Piyush Srivastava"],
    "arxiv": "2605.26808",
    "paper_version": "v1 (2026-05-26)",
    "collection_anchor": "iSD2q5Tius",
    "author_code": "https://github.com/nishantpratimdas/innovation-empirical-explorations",
}


def claim_c1():
    model = I.FactModel(100, 10, g_U=0.15, g_H=0.05, rng=np.random.default_rng(42))
    return {
        "paper_claim": "Definition 3.1 and Observation 3.2: innovation is g(U)>0, and hallucination implies innovation.",
        "status": "FINITE_INNOVATION_DEFINITION_PROXY",
        "finite_proxy_passed": model.g_U > 0 and model.g_H > 0,
        "limitation": "A finite label distribution checks the definitions; it does not reproduce the abstract Kalai-Vempala framework or Observation 3.2 proof.",
        "evidence": {"g_U": model.g_U, "g_H": model.g_H, "normalization": model.p_known + model.g_U + model.g_H},
    }


def claim_c2():
    U_size = 50
    K_values = [5, 10, 20, 30]
    trials = 4000
    rows = []
    for K in K_values:
        rng = np.random.default_rng(100 + K)
        hallucinating_events = 0
        for _ in range(trials):
            factual = rng.choice(U_size, size=K, replace=False)
            hallucinating_events += int(0 not in factual)
        observed = hallucinating_events / trials
        bound = 1.0 - K / U_size
        rows.append({
            "K": K,
            "U_size": U_size,
            "theoretical_probability_bound": bound,
            "observed_finite_probability": observed,
            "absolute_error": abs(observed - bound),
            "passed": abs(observed - bound) < 0.03,
        })
    return {
        "paper_claim": "Theorem 3.3: if g(U)>0, then Pr[g(H)>0 | X] is at least 1-K/|U| under K-sparsity and Regular Facts.",
        "status": "FINITE_REGULAR_FACTS_PROBABILITY_PROXY",
        "finite_proxy_passed": all(row["passed"] for row in rows),
        "limitation": "The finite world chooses exactly K factual unseen statements and checks one positive-mass unseen output; no posterior meta-distribution or general proof is reproduced.",
        "evidence": {"rows": rows, "trials": trials},
    }


def claim_c3():
    rows = []
    for p_missing in [0.05, 0.1, 0.3, 0.5]:
        construction = I.calibrated_missing_mass(p_missing)
        rows.append({
            "p_missing": p_missing,
            "p_U": construction["p_U"],
            "g_U": construction["g_U"],
            "tv_error": construction["tv_error"],
            "innovates": construction["g_U"] > 0,
        })
    return {
        "paper_claim": "Proposition 3.4: calibration plus positive missing mass implies innovation.",
        "status": "FINITE_CALIBRATION_CONSTRUCTION_PROXY",
        "finite_proxy_passed": all(row["innovates"] for row in rows),
        "limitation": "The construction sets g(U)=p(U) by definition; it illustrates the implication but does not implement arbitrary partitions, document distributions, or the proof.",
        "evidence": {"rows": rows},
    }


def claim_c4():
    U_size = 100
    K = 10
    g_U = 0.2
    delta = 0.5
    bound = g_U * (1.0 - K / (delta * U_size))
    trials = 1000
    masses = [
        I.regular_world_hallucination_mass(
            g_U, U_size, K, rng=np.random.default_rng(2000 + trial)
        )
        for trial in range(trials)
    ]
    fraction = sum(mass >= bound for mass in masses) / trials
    return {
        "paper_claim": "Theorem 4.1: the Markov-style hallucination-rate lower bound holds with probability at least 1-delta for delta in (K/|U|, 1).",
        "status": "FINITE_MARKOV_BOUND_PROXY",
        "finite_proxy_passed": delta > K / U_size and fraction >= 1.0 - delta,
        "limitation": "Uniform finite worlds make g(H) deterministic here; this checks the inequality in a special construction, not the conditional posterior theorem.",
        "evidence": {
            "U_size": U_size,
            "K": K,
            "g_U": g_U,
            "delta": delta,
            "bound": bound,
            "observed_fraction": fraction,
            "min_g_H": min(masses),
            "max_g_H": max(masses),
            "trials": trials,
        },
    }


def claim_c5():
    U_size = 100
    K = 10
    g_U = 0.2
    bound = g_U / (K + 1)
    probability_bound = 1.0 - K / U_size
    trials = 1000
    masses = [
        I.regular_world_hallucination_mass(
            g_U, U_size, K, rng=np.random.default_rng(3000 + trial)
        )
        for trial in range(trials)
    ]
    fraction = sum(mass >= bound for mass in masses) / trials
    return {
        "paper_claim": "Theorem 4.2: g(H) is at least g(U)/(K+1) with probability at least 1-K/|U|.",
        "status": "FINITE_HIGH_CONFIDENCE_BOUND_PROXY",
        "finite_proxy_passed": fraction >= probability_bound,
        "limitation": "The finite model has uniform mass over unseen statements and exactly K factual unseen statements; the two-case proof and arbitrary model distributions are not reproduced.",
        "evidence": {
            "U_size": U_size,
            "K": K,
            "g_U": g_U,
            "bound": bound,
            "probability_bound": probability_bound,
            "observed_fraction": fraction,
            "trials": trials,
        },
    }


def claim_c6():
    rows = []
    for p_missing in [0.1, 0.3, 0.5]:
        construction = I.calibrated_missing_mass(p_missing)
        lower_bound = construction["p_U"] / 11.0 - construction["tv_error"]
        rows.append({
            "p_missing": p_missing,
            "g_U": construction["g_U"],
            "lower_bound": lower_bound,
            "holds": construction["g_U"] >= lower_bound,
        })
    return {
        "paper_claim": "Proposition 4.3: g(U) >= p(U)/(K+1) - ||g-p^Pi||_TV.",
        "status": "FINITE_MISSING_MASS_ALGEBRA_PROXY",
        "finite_proxy_passed": all(row["holds"] for row in rows),
        "limitation": "The calibrated construction has zero total-variation error and therefore makes the inequality easy; no unknown p, partition, or nonzero-miscalibration case is reproduced.",
        "evidence": {"K": 10, "rows": rows},
    }


def main():
    claims = {
        "C1_innovation_definition": claim_c1(),
        "C2_innovation_implies_hallucination": claim_c2(),
        "C3_calibration_missing_mass": claim_c3(),
        "C4_markov_bound": claim_c4(),
        "C5_high_confidence_bound": claim_c5(),
        "C6_missing_mass_innovation": claim_c6(),
    }
    finite_passed = sum(claim["finite_proxy_passed"] for claim in claims.values())
    verdict = {
        "paper": PAPER,
        "scope": "bounded_clean_room_numpy_finite_proxy",
        "claims": claims,
        "finite_proxy_diagnostics_passed": finite_passed,
        "finite_proxy_diagnostics_total": 6,
        "paper_claims_verified": 0,
        "paper_claims_total": 6,
        "overall_status": "INCONCLUSIVE",
        "not_run": [
            "general probabilistic proofs under the Kalai-Vempala framework",
            "arbitrary posterior meta-distributions and Regular Facts",
            "nonzero-miscalibration Proposition 4.3 cases",
            "Section 5 n-gram, semantic-innovation, and human/model-judge experiments",
        ],
    }
    with open(os.path.join(OUT, "verdict.json"), "w", encoding="utf-8") as handle:
        json.dump(verdict, handle, indent=2)
        handle.write("\n")
    print(
        f"Finite proxy diagnostics passed: {finite_passed}/6\n"
        "Paper-level claims independently verified: 0/6\n"
        "Overall status: INCONCLUSIVE\n"
        "Saved outputs/verdict.json"
    )


if __name__ == "__main__":
    main()
