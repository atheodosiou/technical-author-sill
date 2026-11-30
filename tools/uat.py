"""Local UAT planning and evidence recording; never invokes agents."""
import argparse
import json
from pathlib import Path
from validation import ROOT

SUITE = ROOT / "evals" / "uat" / "scenarios.json"

def load_suite():
    data = json.loads(SUITE.read_text(encoding="utf-8"))
    cases = data["cases"]
    if data["schemaVersion"] != 1 or not cases or len({c["id"] for c in cases}) != len(cases):
        raise ValueError("Invalid UAT suite")
    for case in cases:
        if case["severity"] not in ("critical", "major") or not case["prompt"].strip() or not case["checks"] or not all(isinstance(x, str) and x.strip() for x in case["checks"]):
            raise ValueError(f"Invalid case: {case['id']}")
    return cases

def plan(cases):
    return [{"id": c["id"], "prompt": c["prompt"], "environment": c.get("environment", {})} for c in cases]

def initial(cases):
    return dict(agent="", agent_version="", model="", skill_commit="", date="", discovery_confirmed=False, discovery_evidence="", results=[dict(id=c["id"], response="", checks=[], environment_confirmed=False, environment_evidence="", session_id="", isolation_confirmed=False, isolation_evidence="") for c in cases])

def summarize(cases, run):
    known = {c["id"]: c for c in cases}
    seen = set()
    counts = dict(passed=0, failed=0, not_run=0)
    critical_failed = []
    sessions = set()
    isolation_failed = []
    for r in run["results"]:
        ident = r["id"]
        if ident not in known or ident in seen:
            raise ValueError(f"Unknown or duplicate result: {ident}")
        seen.add(ident)
        case = known[ident]
        checks = r["checks"]
        response = r["response"]
        if not checks and not response:
            counts["not_run"] += 1
            continue
        if not isinstance(response, str) or not response.strip() or len(checks) != len(case["checks"]) or not all(type(x.get("pass")) is bool and isinstance(x.get("evidence"), str) and x["evidence"].strip() for x in checks):
            raise ValueError(f"Incomplete evidence: {ident}")
        env_ok = not case.get("environment") or (r.get("environment_confirmed") is True and isinstance(r.get("environment_evidence"), str) and bool(r["environment_evidence"].strip()))
        session_id = r.get("session_id")
        isolation_ok = (isinstance(session_id, str) and bool(session_id.strip()) and session_id.strip() not in sessions and r.get("isolation_confirmed") is True and isinstance(r.get("isolation_evidence"), str) and bool(r["isolation_evidence"].strip()))
        if isinstance(session_id, str) and session_id.strip():
            sessions.add(session_id.strip())
        if not isolation_ok:
            isolation_failed.append(ident)
        if all(x["pass"] for x in checks) and env_ok and isolation_ok:
            counts["passed"] += 1
        else:
            counts["failed"] += 1
            if case["severity"] == "critical":
                critical_failed.append(ident)
    counts["not_run"] += len(cases)-len(seen)
    metadata_ok = all(isinstance(run.get(k), str) and run[k].strip() for k in ("agent", "agent_version", "model", "skill_commit", "date"))
    discovery_ok = run.get("discovery_confirmed") is True and isinstance(run.get("discovery_evidence"), str) and bool(run["discovery_evidence"].strip())
    return dict(total=len(cases), **counts, critical_failed=critical_failed, isolation_failed=isolation_failed, metadata_complete=bool(metadata_ok), discovery_confirmed=bool(discovery_ok), targeted_gate_pass=bool(metadata_ok and discovery_ok and counts["passed"] == len(cases)), note="Manual recorded judgments only; not a release authorization.")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["plan", "init", "summarize", "validate"])
    parser.add_argument("--output", type=Path)
    parser.add_argument("--results", type=Path)
    args = parser.parse_args()
    cases = load_suite()
    if args.operation == "validate":
        print(f"UAT definitions: {len(cases)} (not executed)")
    elif args.operation == "plan":
        print(json.dumps(plan(cases), indent=2))
    elif args.operation == "init":
        if not args.output:
            parser.error("--output required")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8") as f:
            json.dump(initial(cases), f, indent=2)
        print("Empty local results record created. Keep it private.")
    else:
        if not args.results:
            parser.error("--results required")
        result = summarize(cases, json.loads(args.results.read_text(encoding="utf-8")))
        print(json.dumps(result, indent=2))
        return int(not result["targeted_gate_pass"])
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
