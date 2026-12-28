"""Behavior checks on fictional campaigns. No external tools or services."""
import csv
from datetime import date, timedelta
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/gtm/scripts"))
from campaign import plan
from core import AUDIENCE, OUTCOMES, init, load, new_campaign, play_library, rows, save, workspace
from demo import DEMO_RULE, example
from learning import keep, preview, recall, retire
from results import handoff, review, recheck

TODAY = date(2026, 12, 28)


def write_csv(path, fields, records):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


class Case(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.base, self.config = example(self.root / "sample", TODAY)
        self.wave = self.base / "campaigns" / "next-wave"
        self.first = self.base / "campaigns" / "first-wave"
        self.audience = rows(self.wave / "audience.csv", AUDIENCE)

    def brief(self, **args):
        path = self.wave / "brief.json"
        save(path, dict(load(path), **args), replace=True)

    def check(self):
        return plan(self.base, self.config, "next-wave", TODAY)

    def change(self, key, **kwargs):
        next(r for r in self.audience if r["id"] == key).update(**kwargs)
        write_csv(self.wave / "audience.csv", AUDIENCE, self.audience)

    def row(self, key):
        return next(r for r in self.check()["decisions"] if r["id"] == key)

    def show_review(self):
        return review(self.base, self.config, "first-wave", TODAY)

    def show_preview(self, rule=DEMO_RULE):
        return preview(self.base, self.config, "next-wave", TODAY, *rule)

    def apply(self, p, rule=DEMO_RULE):
        return keep(self.base, self.config, "next-wave", TODAY, *rule, p["preview"], "Pilot operator")


class Campaign(Case):
    def test_partition(self):
        d = self.check()
        self.assertEqual(d["total"], 15)
        self.assertEqual(sum(d["counts"].values()), d["total"])
        self.assertEqual(d["counts"], dict(review=3, draft=1, revise=1, enrich=1, hold=6, skip=3))
        self.assertEqual([r["id"] for r in d["packet"]], ["alder", "birch", "cedar"])
        self.assertEqual(len({r["domain"] for r in d["packet"]}), len(d["packet"]))
        self.assertTrue(d["warnings"])

    def test_alternate_warm_path_and_permission(self):
        self.assertEqual(self.row("alder-alt")["reasons"], ["another_route_at_account"])
        self.change("alder", via="")
        self.assertEqual(self.row("alder")["action"], "hold")
        self.assertEqual(self.row("alder-alt")["action"], "draft")
        self.change("alder-alt", route_ok="unknown")
        self.assertEqual(self.row("alder-alt")["action"], "hold")

    def test_intro_only_never_falls_back_to_cold(self):
        self.brief(routes=["intro"])
        self.change("alder", via="")
        self.assertFalse(self.check()["packet"])
        self.assertEqual(self.row("alder-alt")["reasons"], ["route_outside_play"])
        self.assertFalse(self.check()["enrichment"]["ids"])

    def test_opt_out_and_account_blocks_precede_spend(self):
        self.change("dune", opt_out="yes")
        self.assertEqual(self.row("dune")["action"], "skip")
        self.assertEqual(self.check()["enrichment"]["ids"], ["elm"])
        (self.base / "blocks.csv").write_text("kind,value,source\ndomain,WWW.ELM.EXAMPLE.,crm:11\nid,cedar,crm:44\n")
        self.assertEqual(self.check()["enrichment"]["planned_max_cents"], 0)
        self.assertEqual(self.row("cedar")["action"], "skip")

    def test_another_wave_records_objection(self):
        first = rows(self.first / "audience.csv", AUDIENCE)
        first.append(dict(self.audience[0], opt_out="yes"))
        write_csv(self.first / "audience.csv", AUDIENCE, first)
        self.assertEqual(self.row("alder")["action"], "skip")

    def test_other_people_at_existing_customers(self):
        for state in ("customer", "active_deal", "partner", "competitor"):
            self.change("alder-alt", state=state)
            self.assertEqual(self.row("alder")["reasons"], ["protected_account"])

    def test_duplicated_contact(self):
        self.change("elm", id="dune")
        with self.assertRaisesRegex(ValueError, "Repeated contact"):
            self.check()

    def test_row_evidence_and_age_boundaries(self):
        self.change("birch", observed_on="2026-11-28")
        self.assertEqual(self.row("birch")["action"], "review")
        self.change("birch", observed_on="2026-11-27")
        self.assertEqual(self.row("birch")["reasons"], ["stale_signal"])
        for v in ("2027-01-01", "2026-13-40", ""):
            self.change("birch", observed_on=v)
            self.assertEqual(self.row("birch")["action"], "hold")
        self.change("birch", observed_on="2026-12-27", source="")
        self.assertEqual(self.row("birch")["reasons"], ["missing_evidence"])

    def test_cooldown_across_accounts_and_waves(self):
        self.change("alder-alt", last_touch="2026-12-15")
        self.assertEqual(self.row("alder")["action"], "hold")
        self.change("alder-alt", last_touch="2026-12-14")
        self.assertEqual(self.row("alder")["action"], "review")
        self.change("dune", domain="estuary.example")
        self.assertEqual(self.row("dune")["reasons"], ["recent_contact"])
        self.change("alder-alt", last_touch="")
        self.assertEqual(self.row("alder")["action"], "hold")

    def test_waterfall_costs_explicit_and_unknown(self):
        self.brief(budget_cents=100)
        self.assertEqual(self.check()["enrichment"]["planned_max_cents"], 100)
        self.brief(providers=[{"name": "a", "max_cents": None}])
        self.assertEqual(self.row("dune")["reasons"], ["no_cost_ceiling"])
        self.assertIsNone(self.check()["enrichment"]["per_contact_max_cents"])
        self.brief(providers=[{"name": "a", "max_cents": 0}])
        self.assertEqual(self.check()["enrichment"]["ids"], ["dune", "elm"])
        self.assertEqual(self.check()["enrichment"]["spent_cents"], 0)

    def test_hard_budget_and_sharing_checks(self):
        self.brief(budget_cents=49)
        self.assertEqual(self.row("dune")["reasons"], ["over_enrichment_budget"])
        self.brief(budget_cents=800)
        for kwargs in ({"share_ok": "no"}, {"email_status": "catch_all"}, {"email_status": "unknown"}):
            self.change("dune", **kwargs)
            self.assertNotIn("dune", self.check()["enrichment"]["ids"])

    def test_invalid_budget_values(self):
        for amount in (-5, True, 2.5, "12", None):
            self.brief(budget_cents=amount)
            with self.assertRaises(ValueError):
                self.check()

    def test_no_fake_proof_or_template_leak(self):
        self.assertEqual(self.row("maple")["reasons"], ["number_needs_source"])
        path = self.wave / "drafts.json"
        original = load(path)
        for field, value in (("message", "Hi {{first}}"), ("message", " "), ("route", "intro"),
                             ("source", "different"), ("proof_id", "fabricated"),
                             ("message", "We increased efficiency by 13.7%.")):
            item = dict(original["cedar"])
            item[field] = value
            save(path, dict(original, cedar=item), replace=True)
            self.assertEqual(self.row("cedar")["action"], "revise")
            self.assertNotIn("cedar", [r["id"] for r in self.check()["packet"]])

    def test_only_local_handoff_and_recheck(self):
        plan1 = self.check()
        self.change("cedar", opt_out="yes")
        with self.assertRaisesRegex(ValueError, "changed"):
            handoff(self.base, self.config, "next-wave", self.check(), plan1["revision"])
        plan2 = self.check()
        res = handoff(self.base, self.config, "next-wave", plan2, plan2["revision"])
        self.assertEqual(res["sent"], 0)
        packet = load(Path(res["file"]))
        self.assertEqual([r["id"] for r in packet["packet"]], ["alder", "birch"])
        self.assertNotIn("maple", json.dumps(packet))
        with self.assertRaises(ValueError):
            handoff(self.base, self.config, "next-wave", plan2, plan2["revision"])

    def test_bad_ids_and_paths(self):
        for name in ("../../escaped", "/foo", "a#b", "", "a b", "a/b"):
            with self.assertRaises(ValueError):
                new_campaign(self.base, name)
        file = self.wave / "drafts.json"
        file.rename(self.wave / "stored.json")
        file.symlink_to(self.wave / "stored.json")
        with self.assertRaises(ValueError):
            self.check()

    def test_missing_extra_or_repeat_headers(self):
        for value in ("id,company\nx,x\n", "id,id,value\n", ",".join(AUDIENCE) + ",ignore\n"):
            (self.wave / "audience.csv").write_text(value)
            with self.assertRaises(ValueError):
                self.check()

    def test_invalid_or_duplicate_keys(self):
        (self.wave / "drafts.json").write_text('{"alder": {}, "alder": {}}')
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            self.check()

    def test_clip_pilot_limit(self):
        self.brief(pilot_limit=1)
        self.assertEqual([p["id"] for p in self.check()["packet"]], ["alder"])
        self.assertEqual(self.check()["enrichment"]["planned_max_cents"], 0)

    def test_recheck_excludes_suppressed_changed_and_replacements(self):
        baseline = self.check()
        handoff(self.base, self.config, "next-wave", baseline, baseline["revision"])
        stored = (self.wave / "handoff.json").read_bytes()
        self.change("alder", opt_out="yes")
        drafts = self.wave / "drafts.json"
        messages = load(drafts)
        messages["birch"]["message"] = "Could you use a checklist?"
        messages["alder-alt"] = dict(messages["cedar"], source=self.audience[1]["source"])
        save(drafts, messages, replace=True)
        actual = self.check()
        self.assertIn("alder-alt", [x["id"] for x in actual["packet"]])
        res = recheck(self.base, self.config, "next-wave", TODAY, actual)
        self.assertEqual([x["id"] for x in res["still_for_review"]], ["cedar"])
        self.assertEqual({r["id"] for r in res["withheld"]}, {"alder", "birch"})
        self.assertEqual(stored, (self.wave / "handoff.json").read_bytes())

    def test_recheck_omits_sent_and_expired_drafts(self):
        actual = plan(self.base, self.config, "first-wave", TODAY)
        result = recheck(self.base, self.config, "first-wave", TODAY, actual)
        self.assertEqual(result["still_for_review"], [])
        self.assertEqual([r["reasons"] for r in result["withheld"]].count(["already_contacted"]), 5)
        self.assertIn({"id": "field", "reasons": ["stale_signal"]}, result["withheld"])

    def test_recheck_preserves_original_age_after_retirement(self):
        rule = self.apply(self.show_preview())
        baseline = self.check()
        handoff(self.base, self.config, "next-wave", baseline, baseline["revision"])
        retire(self.base, self.config, rule["saved"], TODAY, "Pilot operator", "Policy changed.")
        later = TODAY + timedelta(days=8)
        current = plan(self.base, self.config, "next-wave", later)
        result = recheck(self.base, self.config, "next-wave", later, current)
        self.assertIn({"id": "cedar", "reasons": ["expired_under_original_window"]}, result["withheld"])

    def test_starters_and_repeat_do_not_move_customers(self):
        for starter in play_library():
            dest = new_campaign(self.base, starter["id"], template=starter["id"])
            self.assertEqual(load(dest / "brief.json")["budget_cents"], 0)
            self.assertFalse(rows(dest / "audience.csv", AUDIENCE))
        dest = new_campaign(self.base, "more", prior="first-wave")
        self.assertEqual(load(dest / "brief.json"), load(self.first / "brief.json"))
        self.assertFalse(rows(dest / "audience.csv", AUDIENCE))
        self.assertFalse(rows(dest / "outcomes.csv", OUTCOMES))
        self.assertFalse(load(dest / "drafts.json"))
        with self.assertRaises(ValueError):
            play_library("../no")
