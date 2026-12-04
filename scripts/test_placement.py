"""#176: `measured.require_allocation: true`, a profile's `placement` and the rows' sidecars must agree.

The flag asserted a guarantee that nothing enforced: the toolkit judged the recorded CPU set but accepted
`placement: declared`. Now the profile says which placement its rows have (`allocated`: launched through
`srun -c <threads>`; `declared`: pinned with taskset, the page says "declared set") and the judge refuses a
sidecar that says anything else, so a dataset cannot publish a row that contradicts the flag."""
from pathlib import Path
import unittest

import yaml
from campaign_toolkit import allocation

import record_run
import test_pinned

ROOT = Path(__file__).resolve().parents[1]


def measured_profiles():
    declared = yaml.safe_load((ROOT / 'benchmarks/profiles.yaml').read_text())['profiles']
    return [p for p in declared if isinstance(p, dict) and not p.get('retired') and p.get('role') == 'measurement']


def required(profile):
    return profile.get('placement', 'allocated')


def verdict(profile, row, placement):
    """allocation.judge on one row of `profile` whose two cells report exactly the declared CPUs."""
    cpus = row['measured']
    numa = {'0': cpus}  # one node: this test is about who placed the set, #171 is tested in test_cpu_sets
    cells = [{'observed_cpus': cpus, 'placement': placement}] * 2
    return allocation.judge({str(row['threads']): cpus}, {row['threads']: cells}, numa, required(profile))


class PlacementAgreesWithTheFlagTest(unittest.TestCase):
    def test_the_campaign_asks_for_allocation(self):
        campaign = yaml.safe_load((ROOT / 'benchmarks/campaign.yaml').read_text())
        self.assertIs(campaign['measured']['require_allocation'], True)

    def test_every_measured_profile_states_its_placement(self):
        # allocated is the toolkit default, so a withdrawal is explicit; and a profile never leaves it implicit here
        for p in measured_profiles():
            with self.subTest(profile=p['name']):
                self.assertIn(p.get('placement'), ('allocated', 'declared'))

    def test_a_row_whose_sidecar_contradicts_the_profile_cannot_publish(self):
        for p in measured_profiles():
            for row in p.get('thread_rows') or []:
                wrong = 'declared' if required(p) == 'allocated' else 'allocated'
                with self.subTest(profile=p['name'], threads=row['threads']):
                    bad = verdict(p, row, wrong)
                    self.assertFalse(bad['ok'])
                    self.assertIn(f"requires `placement: {required(p)}`", bad['rows'][str(row['threads'])]['problems'][0])

    def test_a_row_whose_sidecar_agrees_with_the_profile_passes(self):
        for p in measured_profiles():
            for row in p.get('thread_rows') or []:
                with self.subTest(profile=p['name'], threads=row['threads']):
                    good = verdict(p, row, required(p))
                    self.assertTrue(good['ok'], good)

    def test_the_issue_176_sidecar_fails_under_the_ohtaka_cpu_profile(self):
        # observed_cpus 0-15, threads 16, placement: declared: the first ohtaka re-measurement
        p = next(p for p in measured_profiles() if p['name'] == 'ohtaka-cpu')
        row = next(r for r in p['thread_rows'] if r['threads'] == 16)
        self.assertFalse(verdict(p, row, 'declared')['ok'])
        self.assertTrue(verdict(p, row, 'allocated')['ok'])


class ProfilePlacementReachesTheRunTest(unittest.TestCase):
    """#178: the profile's `placement` is consumed. Take the environment `record_run` builds for the profile,
    run `pinned.sh` under it with fake programs, and compare what the harness was told with what the profile
    declares -- so a profile whose placement nothing plumbs through fails here, not on the cluster."""

    def launched_with(self, profile, environ):
        t = test_pinned.PinnedTest('test_placement_is_declared_by_default_and_the_harness_is_told')
        self.addCleanup(t.doCleanups)
        extra = {k: v for k, v in environ.items() if k == 'PINNED_PLACEMENT'}
        if extra.get('PINNED_PLACEMENT') == 'allocated':
            extra['SLURM_JOB_ID'] = '7'
            extra['PINNED_EVIDENCE_DIR'] = str(Path(__import__('tempfile').gettempdir()) / 'placement-test-ev')
        root, _, result = t._run_evidence(0, **extra)
        self.assertEqual(result.returncode, 0, result.stderr)
        return (root / 'placement').read_text(), (root / 'srun').exists(), (root / 'taskset').exists()

    def test_every_measured_profile_runs_with_the_placement_it_declares(self):
        for p in measured_profiles():
            with self.subTest(profile=p['name']):
                environ = {}
                record_run.apply_placement(p, environ)
                used, srun, taskset = self.launched_with(p, environ)
                self.assertEqual(used, p['placement'], f"{p['name']} declares {p['placement']} but the run used {used}")
                self.assertEqual((srun, taskset), (p['placement'] == 'allocated', p['placement'] == 'declared'))

    def test_a_run_that_does_not_set_the_placement_is_caught_for_an_allocated_profile(self):
        p = next(p for p in measured_profiles() if p['name'] == 'ohtaka-cpu')
        used, _, _ = self.launched_with(p, {})  # what the recorder did before #178: nothing set
        self.assertNotEqual(used, p['placement'])

    def test_a_contradicting_ambient_value_is_refused(self):
        p = next(p for p in measured_profiles() if p['name'] == 'ohtaka-cpu')
        with self.assertRaises(SystemExit) as raised:
            record_run.apply_placement(p, {'PINNED_PLACEMENT': 'declared'})
        self.assertIn('contradicts', str(raised.exception))

    def test_a_profile_without_the_field_clears_a_stale_value(self):
        environ = {'PINNED_PLACEMENT': 'allocated'}
        self.assertIsNone(record_run.apply_placement({'name': 'x'}, environ))
        self.assertNotIn('PINNED_PLACEMENT', environ)


if __name__ == '__main__':
    unittest.main()
