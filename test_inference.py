import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from inference_engine import combine_cf, run_inference


class InferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "tests" / "test_cases.json").open(encoding="utf-8") as file:
            cls.cases = json.load(file)

    def test_all_scenarios(self):
        for case in self.cases:
            with self.subTest(case=case["id"]):
                result = run_inference(case["input"])
                actual = result["ranked_results"][0]["code"] if result["ranked_results"] else None
                self.assertEqual(actual, case["expected"])

    def test_cf_combination(self):
        self.assertEqual(combine_cf(0.5, 0.4), 0.7)

    def test_invalid_cf_rejected(self):
        with self.assertRaises(ValueError):
            run_inference({"G01": 1.5})


if __name__ == "__main__":
    unittest.main()
