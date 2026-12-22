"""driver-bench/predict.py (#272): the sum, the nested-call rule and the flag."""
import importlib.util
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "driver_predict", Path(__file__).resolve().parents[1] / "driver-bench" / "predict.py"
)
predict = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(predict)

PLAN = "driver_plan 16 16 0 0 1 16 0 0 0"
TRSM = "trsm 0 8 8 1 1 16 0 0 0"
NESTED = "gemm 4 8 4 0 1 16 0 0 0"


class PredictTest(unittest.TestCase):
    def test_nested_calls_are_not_added_again(self):
        calls = [("driver_plan", PLAN), ("top", TRSM), ("nested", NESTED)]
        f2 = {("gemm", 1, "check"): 2.0, ("trsm", 8, "plan"): 5.0}
        kernel, fixed, by = predict.predict_set(calls, {PLAN: 30.0, TRSM: 100.0}, f2)
        self.assertEqual((kernel, fixed), (100.0, 37.0))
        self.assertEqual(dict(by), {"trsm": 100.0})

    def test_f2_order_is_bounded_by_the_smallest_dimension(self):
        self.assertEqual(predict.f2_order(TRSM), 8)
        self.assertEqual(predict.f2_order("gemm 104 8 3 0 1 256 0 0 0"), 1)
        self.assertEqual(predict.f2_order("lu_leaf 256 8 0 0 1 256 0 8 0"), 8)

    def test_calls_need_every_column(self):
        with self.assertRaises(ValueError):
            predict.parse_calls("llt\t16\ttop\ttrsm")

    def test_flag_only_when_the_ranges_are_apart(self):
        self.assertEqual(predict.judge([10, 12], [11, 13]), "no")
        self.assertEqual(predict.judge([20, 22], [11, 13]), "yes")
        self.assertEqual(predict.judge([1, 2], [11, 13]), "yes")
        self.assertEqual(predict.judge([20], [11]), "n/a")


if __name__ == "__main__":
    unittest.main()
