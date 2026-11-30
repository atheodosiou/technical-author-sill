import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from uat import load_suite, plan, initial, summarize

CASE = {"id":"example","severity":"critical","prompt":"test","checks":["expected"],"environment":{"web":False}}

class UATTests(unittest.TestCase):
    def completed(self):
        run = initial([CASE])
        run.update(agent="example", agent_version="1", model="example", skill_commit="abc", date="2026-11-30", discovery_confirmed=True, discovery_evidence="observed")
        run["results"][0].update(response="observed", checks=[{"pass":True,"evidence":"observed"}], environment_confirmed=True, environment_evidence="disabled", session_id="session-1", isolation_confirmed=True, isolation_evidence="fresh disposable session observed")
        return run
    def test_suite(self):
        self.assertEqual(len(load_suite()), 13)
    def test_plan_hides_checks(self):
        self.assertNotIn("checks", plan([CASE])[0])
    def test_empty_not_run(self):
        self.assertEqual(summarize([CASE], initial([CASE]))["not_run"], 1)
    def test_completed(self):
        self.assertTrue(summarize([CASE], self.completed())["targeted_gate_pass"])
    def test_environment_required(self):
        run = self.completed()
        run["results"][0]["environment_confirmed"] = False
        self.assertEqual(summarize([CASE], run)["critical_failed"], ["example"])
    def test_discovery_required(self):
        run = self.completed()
        run["discovery_confirmed"] = False
        self.assertFalse(summarize([CASE], run)["targeted_gate_pass"])
    def test_failed_check(self):
        run = self.completed()
        run["results"][0]["checks"][0]["pass"] = False
        self.assertFalse(summarize([CASE], run)["targeted_gate_pass"])
    def test_missing_evidence(self):
        run = self.completed()
        run["results"][0]["checks"][0]["evidence"] = ""
        with self.assertRaises(ValueError):
            summarize([CASE], run)

    def test_isolation_required(self):
        run = self.completed()
        run["results"][0]["isolation_confirmed"] = False
        result = summarize([CASE], run)
        self.assertEqual(result["isolation_failed"], ["example"])
        self.assertFalse(result["targeted_gate_pass"])

    def test_duplicate_session_rejected(self):
        case2 = dict(CASE, id="other")
        run = self.completed()
        run["results"].append(dict(run["results"][0], id="other"))
        result = summarize([CASE, case2], run)
        self.assertEqual(result["isolation_failed"], ["other"])
        self.assertFalse(result["targeted_gate_pass"])

    def test_isolation_evidence_required(self):
        run = self.completed()
        run["results"][0]["isolation_evidence"] = ""
        self.assertFalse(summarize([CASE], run)["targeted_gate_pass"])
