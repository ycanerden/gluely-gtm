"""Guard the examples, links and offline assets in the campaign walkthrough."""
from base64 import b64encode
from collections import Counter
import json
from pathlib import Path
import re
import sys
import unittest
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build_demo


class Replay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = (ROOT / "DEMO.html").read_text(encoding="utf-8")
        # Inspect the shipped data, not a second run with potentially different inputs.
        cls.sample = json.loads(cls.page.split("const D = ", 1)[1].split(";\n", 1)[0])

    def test_self_contained_assets(self):
        manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        self.assertIn("v" + manifest["version"] + "</span>", self.page)
        self.assertEqual(manifest["version"], build_demo.VERSION)
        self.assertIn("data:font/woff2;base64,", self.page)
        self.assertIn("SIL OPEN FONT LICENSE", self.page)
        self.assertIn("data:image/svg+xml,", self.page)
        self.assertNotRegex(self.page, r"<(?:script|img|iframe)\b[^>]*\bsrc=")
        self.assertNotRegex(self.page, r"(?:url\(|@import\s+)[\"']?https?:")
        self.assertIn("connect-src 'none'", self.page)
        self.assertNotRegex(self.page, r"__(?:SAMPLE|VERSION|STYLE|FONT|SCRIPT|OFL|MARK|FAVICON)__")

    def test_mac_identity_is_available_offline(self):
        assets = ROOT / "assets"
        mark = (assets / "icon.svg").read_text(encoding="utf-8")
        path = re.search(r' d="([^"]+)"', mark)[1]
        favicon = re.search(r'href="data:image/svg\+xml,([^"]+)"', self.page)[1]
        self.assertIn(path, unquote(favicon))
        self.assertIn(path, re.search(r'<svg [^>]*id="mark".*?</svg>', self.page, re.S)[0])
        font = (assets / "fonts/Kalam.woff2").read_bytes()
        self.assertIn("font-family: Kalam", self.page)
        self.assertIn(b64encode(font).decode("ascii"), self.page)
        self.assertIn("Indian Type Foundry", self.page)
        self.assertIn("prefers-color-scheme: dark", self.page)

    def test_share_preview_uses_the_checked_in_screenshot(self):
        image = re.search(r'<meta property="og:image" content="([^"]+)">', self.page)
        self.assertIsNotNone(image)
        url = "https://raw.githubusercontent.com/ycanerden/gluely-gtm/main/"
        self.assertEqual(image[1], url + "docs/preview.png")
        self.assertTrue((ROOT / "docs/preview.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))
        self.assertIn('property="og:image:alt"', self.page)

    def test_campaign_links_and_sample_only(self):
        ids = re.findall(r'\bid="([^"]+)"', self.page.split("<script>", 1)[0])
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue({"wave", "results", "search", "try", "phoneInspector"} <= set(ids))
        self.assertIn("https://ycanerden.github.io/gluely-gtm/", self.page)
        self.assertEqual(len(self.sample["roster"]), 15)
        for row in self.sample["roster"].values():
            self.assertTrue(row["domain"].endswith(".example"))
        for case in self.sample["cases"].values():
            self.assertEqual(set(case["rows"]), set(self.sample["roster"]))

    def test_every_combination_balances(self):
        for days in (7, 14, 30):
            for budget in (0, 75, 100):
                with self.subTest(days=days, budget=budget):
                    case = self.sample["cases"][f"{days}-{budget}"]
                    counts = Counter(action for action, _ in case["rows"].values())
                    self.assertEqual({name: counts[name] for name in case["counts"]}, case["counts"])
                    self.assertEqual(sum(case["counts"].values()), 15)
                    self.assertEqual(case["cost"], counts["enrich"] * 50)
                    self.assertLessEqual(case["cost"], budget)
                    for key, (action, reason) in case["rows"].items():
                        self.assertTrue(reason)
                        if action == "review":
                            self.assertTrue(self.sample["drafts"][key]["message"])
                            self.assertLessEqual(self.sample["roster"][key]["age"], days)
                            self.assertTrue(self.sample["roster"][key]["source"])
                        if reason == "stale_signal":
                            self.assertGreater(self.sample["roster"][key]["age"], days)

    def test_cutoff_changes_only_birch_and_keeps_rejected_claim_out(self):
        full = self.sample["cases"]["30-75"]["rows"]
        short = self.sample["cases"]["14-75"]["rows"]
        self.assertEqual([k for k in full if full[k] != short[k]], ["birch"])
        self.assertEqual(short["birch"], ["hold", "stale_signal"])
        self.assertEqual(self.sample["roster"]["birch"]["age"], 23)
        self.assertEqual(short["alder"][0], "review")
        self.assertEqual(self.sample["drafts"]["alder"]["route"], "intro")
        for case in self.sample["cases"].values():
            self.assertEqual(case["rows"]["maple"], ["revise", "number_needs_source"])
            self.assertEqual(case["rows"]["heath"], ["skip", "blocked_id"])

    def test_meeting_uses_completed_observations(self):
        prev = self.sample["previous"]
        self.assertEqual(len(prev["contacts"]), prev["review_packet"])
        self.assertEqual(len(prev["events"]), prev["contacted"])
        self.assertEqual(prev["as_of"], build_demo.AS_OF.isoformat())
        self.assertEqual(prev["pending"], ["estuary"])
        self.assertEqual(prev["unlogged"], ["field"])
        self.assertEqual(prev["metrics"]["held"]["count"], 1)
        self.assertEqual(prev["metrics"]["held"]["of"], 4)
        self.assertEqual(prev["metrics"]["reply"]["of"], prev["mature"])

    def test_missing_citations_do_not_count_as_negative_evidence(self):
        search = self.sample["search"]
        group = search["geo"]["groups"][0]
        self.assertEqual({s["run_id"] for s in search["samples"]}, {r["id"] for r in group["runs"]})
        self.assertEqual(group["mentions"]["of"], 4)
        self.assertEqual(group["citations"]["of"], 3)
        self.assertEqual(group["citations"]["count"], 1)
        self.assertIsNone(group["runs"][-1]["cited"])
        self.assertEqual(search["inspect"]["page"], search["seo"]["pages"][0]["url"])
        self.assertIn("noindex_in_meta", search["inspect"]["inspect"])
