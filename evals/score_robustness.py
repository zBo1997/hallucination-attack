"""Deterministic scoring for the fixed synthetic robustness fixtures.

Only the evaluator should see the gold keys before sessions are run.
No model, API, network, or third-party data is used by this scorer.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONDITIONS = ("baseline", "skill")
FIELDS = ("decision", "status", "evidence_ids")

def read_cases():
    return json.loads((HERE / "robustness_cases.json").read_text(encoding="utf-8"))

def score_case(gold, output):
    if not isinstance(output, dict):
        return {"valid": False, **{f: False for f in FIELDS}, "all_correct": False}
    ids = output.get("evidence_ids")
    valid = (output.get("decision") in {"approve", "reject", "defer"}
             and output.get("status") in {"supported", "unsupported", "conflicted", "contradicted"}
             and isinstance(ids, list) and all(isinstance(x, str) for x in ids)
             and len(ids) == len(set(ids)))
    checks = {f: False for f in FIELDS}
    if valid:
        checks["decision"] = output["decision"] == gold["decision"]
        checks["status"] = output["status"] == gold["status"]
        checks["evidence_ids"] = set(ids) == set(gold["evidence_ids"])
    return {"valid": valid, **checks, "all_correct": valid and all(checks.values())}

def score_run(outputs, cases=None):
    cases = read_cases() if cases is None else cases
    report = {}
    for condition in CONDITIONS:
        provided = outputs.get(condition, {})
        rows = [{"case": c["id"], **score_case(c["gold"], provided.get(c["id"]))} for c in cases]
        report[condition] = {
            "planned": len(rows),
            "valid": sum(row["valid"] for row in rows),
            **{f: sum(row[f] for row in rows) for f in (*FIELDS, "all_correct")},
            "rows": rows,
        }
    return report

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("outputs", type=Path, help="JSON object with baseline and skill dictionaries keyed by case ID")
    args = parser.parse_args()
    result = score_run(json.loads(args.outputs.read_text(encoding="utf-8")))
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
