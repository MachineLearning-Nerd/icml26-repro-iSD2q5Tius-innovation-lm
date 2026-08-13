"""Validate and publish the conservative evidence gate."""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUTPUTS = ROOT / "outputs"
VERDICT = OUTPUTS / "verdict.json"

EXPECTED_STATUSES = {
    "C1_innovation_definition": "FINITE_INNOVATION_DEFINITION_PROXY",
    "C2_innovation_implies_hallucination": "FINITE_REGULAR_FACTS_PROBABILITY_PROXY",
    "C3_calibration_missing_mass": "FINITE_CALIBRATION_CONSTRUCTION_PROXY",
    "C4_markov_bound": "FINITE_MARKOV_BOUND_PROXY",
    "C5_high_confidence_bound": "FINITE_HIGH_CONFIDENCE_BOUND_PROXY",
    "C6_missing_mass_innovation": "FINITE_MISSING_MASS_ALGEBRA_PROXY",
}


def main() -> int:
    with VERDICT.open(encoding="utf-8") as handle:
        verdict = json.load(handle)
    claims = verdict.get("claims", {})
    errors = []
    for key, expected in EXPECTED_STATUSES.items():
        actual = claims.get(key, {}).get("status")
        if actual != expected:
            errors.append(f"{key}: expected {expected}, got {actual}")
    if verdict.get("finite_proxy_diagnostics_passed") != 6:
        errors.append("finite proxy pass count is not 6")
    if verdict.get("finite_proxy_diagnostics_total") != 6:
        errors.append("finite proxy total is not 6")
    if verdict.get("paper_claims_verified") != 0:
        errors.append("paper-level verified count is not 0")
    if verdict.get("paper_claims_total") != 6:
        errors.append("paper-level claim total is not 6")
    if verdict.get("overall_status") != "INCONCLUSIVE":
        errors.append("overall status is not INCONCLUSIVE")

    passed = not errors
    gate = {
        "paper": "iSD2q5Tius",
        "slug": "icml26-innovation-hallucination",
        "title": verdict["paper"]["title"],
        "authors": verdict["paper"]["authors"],
        "arxiv": verdict["paper"]["arxiv"],
        "paper_version": verdict["paper"]["paper_version"],
        "gate_date": date.today().isoformat(),
        "scope": verdict["scope"],
        "finite_proxy_diagnostics_passed": 6,
        "finite_proxy_diagnostics_total": 6,
        "paper_claims_verified": 0,
        "paper_claims_total": 6,
        "overall_status": "INCONCLUSIVE",
        "tests_passed": passed,
        "publication_gate_passed": passed,
        "checks": {
            "claim_statuses_match_expected": not errors,
            "finite_proxy_count": verdict.get("finite_proxy_diagnostics_passed") == 6,
            "paper_claim_count": (
                verdict.get("paper_claims_verified") == 0
                and verdict.get("paper_claims_total") == 6
            ),
            "conservative_overall_status": verdict.get("overall_status")
            == "INCONCLUSIVE",
        },
        "notes": (
            "The finite objects illustrate the definitions and inequalities in "
            "special constructions. They do not reproduce the paper's "
            "conditional probabilistic proofs or empirical explorations."
        ),
        "errors": errors,
    }
    for path in [OUTPUTS / "gate.json", ROOT / "publication_gate.json"]:
        with path.open("w", encoding="utf-8") as handle:
            json.dump(gate, handle, indent=2)
            handle.write("\n")
    print(
        f"Publication gate: {'PASS' if passed else 'FAIL'}; "
        "finite proxies 6/6; paper claims 0/6; overall INCONCLUSIVE"
    )
    for error in errors:
        print(f"- {error}")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
