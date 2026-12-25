"""Run from the repository root: python -m examples.run_cases."""
import json
from pathlib import Path
from aae import cases

DATA = Path(__file__).resolve().parents[1] / "datasets" / "cases.json"


def run():
    d = json.loads(DATA.read_text())
    return {
        "policy": cases.policy_lookup("password reset identity", d["policy"]),
        "production": cases.bottleneck(d["stages"], 8),
        "insurance": cases.compare_policies(*d["insurance"], ["deductible", "limit", "currency"]),
        "finance": cases.budget_variance(d["budget"]),
        "data_quality": cases.dataset_audit(d["customers"], "id", ["email"]),
        "incident": cases.triage(d["logs"]),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
