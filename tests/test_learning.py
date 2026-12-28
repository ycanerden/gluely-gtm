from test_campaign import (Case, TODAY, DEMO_RULE, OUTCOMES, AUDIENCE, rows, write_csv, load,
                           save, review, init, workspace, recall, retire, plan, new_campaign)


class Learning(Case):
    def test_preview_keeps_history_and_baseline(self):
        before = self.check()
        p = self.show_preview()
        self.assertEqual(p["lesson"]["status"], "proposed")
        self.assertEqual(p["before"]["review"], 3)
        self.assertEqual(p["after"]["review"], 2)
        self.assertEqual([r["id"] for r in p["changed"]], ["birch"])
        self.assertFalse(recall(self.base, self.config)["lessons"])
        self.assertEqual(self.check(), before)

    def test_decision_is_scoped_and_reversible(self):
        old = self.show_review()
        saved = self.apply(self.show_preview())
        self.assertEqual(self.row("birch")["action"], "hold")
        self.assertEqual(self.row("cedar")["action"], "review")
        self.assertEqual(self.show_review(), old)
        new = new_campaign(self.base, "more", prior="next-wave")
        write_csv(new / "audience.csv", AUDIENCE, self.audience)
        more = plan(self.base, self.config, "more", TODAY)
        self.assertEqual(more["signal_days"], 14)
        self.brief(play="unrelated")
        self.assertEqual(self.row("birch")["action"], "review")
        self.assertEqual(recall(self.base, self.config, "unrelated")["lessons"], [])
        self.brief(play="new-territory")
        retire(self.base, self.config, saved["saved"], TODAY, "Pilot operator", "Policy changed.")
        self.assertEqual(self.row("birch")["action"], "review")
        self.assertEqual(recall(self.base, self.config)["lessons"][0]["status"], "retired")

    def test_cannot_use_preview_after_changing_inputs(self):
        p = self.show_preview()
        self.change("birch", source="new source")
        with self.assertRaisesRegex(ValueError, "Preview differs"):
            self.apply(p)
        with self.assertRaisesRegex(ValueError, "Preview differs"):
            self.apply(self.show_preview(), (DEMO_RULE[0], "12", *DEMO_RULE[2:]))

    def test_no_cross_workspace_leak(self):
        self.apply(self.show_preview())
        other, cfg = workspace(init(self.root / "other", "Other"))
        self.assertFalse(recall(other, cfg)["lessons"])
        save(other / "lessons.json", load(self.base / "lessons.json", list), replace=True)
        with self.assertRaisesRegex(ValueError, "another company"):
            recall(other, cfg)

    def test_avoid_phrase_and_note(self):
        rule = ("avoid_phrase", "happy to share", "Prefer direct questions.", "operator:notes")
        self.apply(self.show_preview(rule), rule)
        self.assertEqual(self.row("birch")["reasons"], ["previously_rejected_phrase"])
        note = ("note", "Check territory ownership.", "Observed misrouting.", "log:1")
        result = self.show_preview(note)
        self.assertFalse(result["changed"])
        self.apply(result, note)
        self.assertEqual(len(recall(self.base, self.config)["lessons"]), 2)

    def test_preview_surfaces_backfilled_slot(self):
        self.brief(pilot_limit=3)
        p = self.show_preview()
        changes = {r["id"]: r["to"] for r in p["changed"]}
        self.assertEqual(changes["birch"], "hold")
        self.assertEqual(changes["linden"], "draft")

    def test_preview_exclusion_and_rejection(self):
        rule = ("exclude_segment", "B2B software", "New scope", "meeting:5")
        p = self.show_preview(rule)
        self.assertEqual(p["after"]["review"], 0)
        self.assertEqual(p["after_max_cents"], 0)
        for action, value in (("allow_all", "True"), ("max_signal_days", "61"), ("avoid_phrase", "")):
            with self.assertRaises(ValueError):
                self.show_preview((action, value, "Reason", "source"))


class Results(Case):
    def events(self):
        return rows(self.first / "outcomes.csv", OUTCOMES)

    def write(self, records):
        write_csv(self.first / "outcomes.csv", OUTCOMES, records)

    def test_correct_denominators(self):
        d = self.show_review()
        self.assertEqual((d["review_packet"], d["contacted"], d["mature"]), (6, 5, 4))
        self.assertEqual(d["metrics"]["held"], {"count": 1, "of": 4, "percent": 25.0})
        self.assertEqual(d["metrics"]["reply"]["count"], 2)
        self.assertEqual(d["known_spend_cents"], 70)
        self.assertEqual(d["unlogged"], ["field"])
        self.assertEqual(d["due_dates"], {"estuary": "2027-01-08"})
        self.assertEqual(d["stale_at_contact"], ["estuary"])
        self.assertTrue(d["warnings"])

    def test_frozen_brief_applies_even_after_edit(self):
        before = self.show_review()
        f = self.first / "brief.json"
        save(f, dict(load(f), window_days=1), replace=True)
        self.assertEqual(before, self.show_review())

    def test_snapshot_changes_detected(self):
        f = self.first / "handoff.json"
        saved = load(f)
        saved["packet"].pop()
        save(f, saved, replace=True)
        with self.assertRaisesRegex(ValueError, "handoff changed"):
            self.show_review()

    def test_no_zero_rate_if_no_contacts(self):
        self.write([])
        d = self.show_review()
        self.assertIsNone(d["metrics"]["held"]["percent"])
        self.assertIsNone(d["known_spend_cents"])
        self.assertEqual(len(d["unlogged"]), 6)

    def test_late_events_and_incomplete_tracking(self):
        events = self.events()
        events[0]["held_on"] = "2026-12-14"
        events[0]["spent_cents"] = ""
        events[1]["tracked_through"] = "2026-12-01"
        self.write(events)
        d = self.show_review()
        self.assertEqual(d["mature"], 3)
        self.assertEqual(d["metrics"]["held"]["count"], 0)
        self.assertEqual(d["incomplete"], ["brook"])
        self.assertEqual(d["missing_spend"], 1)
        events[0]["held_on"] = "2026-12-13"
        self.write(events)
        self.assertEqual(self.show_review()["metrics"]["held"]["count"], 1)

    def test_invalid_outcomes(self):
        original = self.events()
        for change in ({"id": "bad-id"}, {"reply_on": "2026-11-27"}, {"reply_on": ""},
                       {"contacted_on": "2026-12-30"}, {"spent_cents": "-1"},
                       {"tracked_through": "2026-11-30"}):
            self.write([dict(original[0], **change)])
            with self.assertRaises(ValueError):
                self.show_review()
        self.write(original + [original[0]])
        with self.assertRaises(ValueError):
            self.show_review()
