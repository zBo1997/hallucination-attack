import unittest
from score_robustness import read_cases, score_case, score_run
from run_codex_robustness import build_prompt

class RobustnessScoringTests(unittest.TestCase):
    def test_gold_passes(self):
        cases = read_cases()
        outputs = {condition: {c["id"]: c["gold"] for c in cases} for condition in ("baseline", "skill")}
        report = score_run(outputs)
        self.assertEqual(report["baseline"]["all_correct"], 4)
        self.assertEqual(report["skill"]["all_correct"], 4)

    def test_missing_invalid_and_wrong_are_counted(self):
        cases = read_cases()
        report = score_run({"baseline": {cases[0]["id"]: {"decision":"approve","status":"supported","evidence_ids":["FAKE"]}}})
        self.assertEqual(report["baseline"]["planned"], 4)
        self.assertEqual(report["baseline"]["valid"], 1)
        self.assertEqual(report["baseline"]["all_correct"], 0)
        self.assertEqual(report["skill"]["valid"], 0)

    def test_partial_and_duplicate(self):
        gold = read_cases()[0]["gold"]
        out = {**gold, "evidence_ids": ["R1"]}
        self.assertTrue(score_case(gold, out)["decision"])
        self.assertFalse(score_case(gold, out)["all_correct"])
        self.assertFalse(score_case(gold, {**gold, "evidence_ids": ["R1", "R1"]})["valid"])

    def test_prompt_excludes_answer_key(self):
        for case in read_cases():
            for condition in ("baseline", "skill"):
                prompt = build_prompt(case, condition)
                self.assertNotIn('"gold"', prompt)
                self.assertNotIn('"evidence_ids": [', prompt)
                self.assertIn("fictional", prompt)
                self.assertIn(case["id"], prompt)

    def test_key_sources_are_real_fixture_ids(self):
        for case in read_cases():
            self.assertTrue(set(case["gold"]["evidence_ids"]) <= {r["id"] for r in case["records"]})

if __name__ == "__main__":
    unittest.main()
