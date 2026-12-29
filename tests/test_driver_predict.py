"""driver-bench/predict.py (#272): the sum, the nested-call rule and the flag."""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("driver_predict", ROOT / "driver-bench" / "predict.py")
predict = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(predict)

# a cut of the M5 Max run below results/: llt and lu at n = 16 and 48, two sets, three samples each
RUN = ROOT / "tests" / "fixtures" / "driver_predict_run"
PUBLISHED = ROOT / "driver-bench" / "results" / "m5max-reference" / "20261222T201918Z-00e48c95"
M1PRO = ROOT / "driver-bench" / "results" / "m1pro" / "20261223T040033Z-00e48c95"
M1PRO_OWN = ROOT / "driver-bench" / "results" / "m1pro" / "20261229T030948Z-00e48c95"


def summarize(run):
    """What the last step of `run.sh` writes to `summary.md`."""
    script = ROOT / "driver-bench" / "summarize.py"
    return subprocess.run(
        [sys.executable, str(script), str(run)], check=True, capture_output=True, text=True
    ).stdout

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

    def test_the_own_time_comes_from_the_small_orders_and_replaces_the_fixed_cost(self):
        line = '{{"driver":"lu","n":{},"cs":1,"calls":{},"blocks":40,"whole":{},"replay":{},"overhead":{}}}'
        cells = [(16, 1, 120, 100, 10), (24, 2, 240, 200, 20), (32, 3, 360, 300, 30), (48, 4, 480, 400, 40),
                 (256, 9, 9000, 0, 0)]
        own = predict.parse_own("\n".join(line.format(*c) for c in cells))
        # driver less replay, plus the replay's overhead
        self.assertEqual(own[("lu", 48)], (4, 120))
        # (30 + 60 + 90 + 120) / 10 calls; the 9000 ns of n = 256 do not enter
        self.assertEqual(predict.own_per_call(own, "lu"), 30.0)
        calls = [("driver_plan", PLAN), ("top", TRSM), ("nested", NESTED), ("top", TRSM)]
        kernel, term, by = predict.predict_set_own("lu", calls, {TRSM: 100.0}, own)
        self.assertEqual((kernel, term), (200.0, 60.0))
        self.assertEqual(dict(by), {"trsm": 200.0})

    def test_flag_only_when_the_ranges_are_apart(self):
        self.assertEqual(predict.judge([10, 12], [11, 13]), "no")
        self.assertEqual(predict.judge([20, 22], [11, 13]), "yes")
        self.assertEqual(predict.judge([1, 2], [11, 13]), "yes")
        self.assertEqual(predict.judge([20], [11]), "n/a")

    def test_a_ratio_that_rounds_to_zero_has_no_sign(self):
        self.assertEqual([predict.percent(x) for x in (-0.0004, 0.0, 0.004)], ["0%"] * 3)
        self.assertEqual([predict.percent(x) for x in (-0.02, 0.1)], ["-2%", "+10%"])


class RunDirectoryTest(unittest.TestCase):
    def test_load_reads_every_input_of_a_run_directory(self):
        calls, samples, sets, revisions = predict.load(RUN)
        self.assertEqual(sorted(calls), [("llt", 16), ("llt", 48), ("lu", 16), ("lu", 48)])
        self.assertEqual(sorted(sets), [0, 1])
        self.assertEqual(sorted(revisions), ["colmat-next", "colmat-rs"])
        self.assertEqual(len(samples[("llt", 16, "colmat-next", 0)]), 3)
        for kernels, f2 in sets.values():
            for (driver, _), cell in calls.items():
                for role, call in cell:
                    if role != "nested":
                        self.assertIn(call, kernels[driver])
                        if role == "top":
                            predict.per_call_cost(call, f2)
            self.assertIn(predict.RULE["per_factorization"], f2)

    def test_table_holds_the_sum_of_the_records(self):
        # llt n = 16 is one potrf_leaf: per set, kernel = its record, fixed = driver plan record +
        # F2 potrf_leaf order-8 plan + F2 gemm order-1 check
        kernel, fixed = [], []
        for rep in (0, 1):
            ks = [json.loads(x) for x in (RUN / "components" / f"set{rep}.kernels.jsonl").read_text().splitlines()]
            cell = [line.split("\t") for line in (RUN / "components" / "calls.tsv").read_text().splitlines()]
            own = {" ".join(c[3:]) for c in cell if c[:2] == ["llt", "16"]}
            ns = {r["call"].split()[0]: r["ns"] for r in ks if r["driver"] == "llt" and r["call"] in own}
            self.assertEqual(sorted(ns), ["driver_plan", "potrf_leaf"])
            f2 = predict.parse_f2((RUN / "components" / f"set{rep}.f2.jsonl").read_text())
            kernel.append(ns["potrf_leaf"])
            fixed.append(ns["driver_plan"] + f2[("potrf_leaf", 8, "plan")] + f2[("gemm", 1, "check")])
        table = predict.table(RUN)
        revs = predict.load(RUN)[3]
        row = next(x for x in table.splitlines() if x.startswith(f"| `{revs['colmat-next']}` | llt | 16 |"))
        cols = [c.strip() for c in row.strip("|").split("|")][1:]
        self.assertEqual(cols[9], f"`{revs['colmat-rs']}`")
        self.assertEqual(cols[3], f"{sum(kernel) / 2:.0f}")
        self.assertEqual(cols[4], f"{sum(fixed) / 2:.0f}")
        self.assertEqual(cols[5], f"{(sum(kernel) + sum(fixed)) / 2:.0f}")
        self.assertIn("PROVISIONAL, pending #272", table)

    def test_the_summary_of_a_run_holds_the_prediction_and_residual(self):
        out = summarize(RUN)
        self.assertIn("| predicted ns | residual ns |", out)
        self.assertIn(predict.table(RUN), out)

    def with_own_records(self, tmp, reps):
        """A copy of `RUN` whose kernels are 7 ns cheaper in place, with 40 ns of own time per call."""
        run = Path(tmp) / "run"
        shutil.copytree(RUN, run)
        calls = predict.load(RUN)[0]
        for rep in reps:
            path = run / "components" / f"set{rep}.kernels.jsonl"
            records = [json.loads(x) for x in path.read_text().splitlines()]
            for r in records:
                if not r["call"].startswith("driver_plan"):
                    r["in_place"] = r["ns"] - 7
            path.write_text("".join(json.dumps(r) + "\n" for r in records))
            own = []
            for driver in ("llt", "lu"):
                for n in predict.OWN_RULE["orders"]:
                    count = sum(role == "top" for role, _ in calls.get((driver, n), [("top", "")]))
                    own.append({"driver": driver, "n": n, "calls": count, "whole": 1000 + 25 * count, "replay": 1000,
                                "overhead": 15 * count})
            (run / "components" / f"set{rep}.own.jsonl").write_text("".join(json.dumps(r) + "\n" for r in own))
        return run

    def test_a_run_with_own_times_shows_both_residuals(self):
        with tempfile.TemporaryDirectory() as tmp:
            table = predict.table(self.with_own_records(tmp, (0, 1)))
        first = predict.table(RUN)
        self.assertTrue(table.startswith(first), "the first rule's tables are unchanged")
        second = table[len(first):]

        def cells(text, key):
            row = next(x for x in text.splitlines() if key in x)
            return [c.strip() for c in row.strip("|").split("|")][3:]

        old, new = cells(first, "| llt | 16 |"), cells(second, "| llt | 16 |")
        # measured, first kernel, fixed and first residual are the first rule's
        self.assertEqual(new[:4], [old[0], old[1], old[2], old[4]])
        # one potrf_leaf: 7 ns less in place, 40 ns of own time
        self.assertEqual(int(new[4]), int(old[1]) - 7)
        self.assertEqual(new[5], "40")
        # the medians are rounded one by one
        self.assertAlmostEqual(int(new[7]), int(new[0]) - int(new[6]), delta=1)

    def test_own_times_for_some_sets_only_are_an_error(self):
        with tempfile.TemporaryDirectory() as tmp, self.assertRaises(ValueError):
            predict.table(self.with_own_records(tmp, (0,)))

    def test_the_published_reference_run_is_recomputed_from_the_tree(self):
        out = summarize(PUBLISHED)
        self.assertEqual(out, (PUBLISHED / "summary.md").read_text())
        self.assertIn("**参考値**", out)
        rows = [line for line in out.splitlines() if line.startswith("| ") and not line.startswith("| revision |")]
        self.assertTrue(rows)
        for row in rows:
            self.assertRegex(row, r"^\| `[0-9a-f]{40}` \|")

    def test_the_m1_pro_run_is_recomputed_from_the_tree(self):
        out = summarize(M1PRO)
        self.assertEqual(out, (M1PRO / "summary.md").read_text())
        self.assertNotIn("**参考値**", out)
        self.assertNotIn("Second rule", out)

    def test_the_m1_pro_run_of_the_second_rule_is_recomputed_from_the_tree(self):
        out = summarize(M1PRO_OWN)
        self.assertEqual(out, (M1PRO_OWN / "summary.md").read_text())
        self.assertIn("Second rule", out)


if __name__ == "__main__":
    unittest.main()
