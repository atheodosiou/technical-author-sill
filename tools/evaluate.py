"""Prepare manual agent evaluations and summarize evidence-backed results."""
import argparse
import json
from pathlib import Path
from validation import ROOT, load_cases

def plan(cases):
    return [{"id": c["id"], "prompt": c["prompt"], "environment": c.get("environment", {})} for c in cases]

def summarize(cases, run):
    for key in ("agent", "model", "agent_version", "skill_commit", "date"):
        if not isinstance(run.get(key), str) or not run[key].strip():
            raise ValueError(f"Missing run metadata: {key}")
    known = {c["id"]: c for c in cases}
    seen = set()
    passed = failed = 0
    for result in run.get("results", []):
        ident = result.get("id")
        if ident not in known or ident in seen:
            raise ValueError(f"Unknown or duplicate result: {ident}")
        seen.add(ident)
        expected = known[ident]["expected"]
        count = len(expected["must"]) + len(expected["mustNot"]) + int("mode" in expected)
        checks = result.get("checks", [])
        if len(checks) != count or not all(type(c.get("pass")) is bool and isinstance(c.get("evidence"), str) and c["evidence"].strip() for c in checks):
            raise ValueError(f"{ident}: each expectation requires a Boolean and evidence")
        if not isinstance(result.get("response"), str) or not result["response"].strip():
            raise ValueError(f"{ident}: missing observed response")
        if all(c["pass"] for c in checks):
            passed += 1
        else:
            failed += 1
    return {"total": len(cases), "passed": passed, "failed": failed, "not_run": len(cases)-len(seen), "coverage": len(seen)/len(cases), "note": "Manual reviewer judgments, not independent automated semantic verification"}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["plan", "summarize"])
    parser.add_argument("--results", type=Path)
    args = parser.parse_args()
    cases = load_cases(ROOT / "evals")
    if args.operation == "plan":
        print(json.dumps(plan(cases), indent=2))
        return 0
    if not args.results:
        parser.error("--results required for summarize")
    result = summarize(cases, json.loads(args.results.read_text(encoding="utf-8")))
    print(json.dumps(result, indent=2))
    return int(bool(result["failed"] or result["not_run"]))

if __name__ == "__main__":
    raise SystemExit(main())
