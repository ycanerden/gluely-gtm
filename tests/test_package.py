"""Reproduce the user's first use in a clean project, from each installation path."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build_demo


class Project(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name).resolve()

    def cmd(self, name, *args, ok=True):
        res = subprocess.run([sys.executable, "-B", str(ROOT / name), *map(str, args)],
                             cwd=self.project, capture_output=True, text=True, timeout=20)
        if ok:
            self.assertEqual(res.returncode, 0, res.stderr)
        else:
            self.assertNotEqual(res.returncode, 0, res.stdout)
            self.assertNotIn("Traceback", res.stderr)
        return res

    def gtm(self, *args):
        return json.loads(self.cmd("gtm.py", "--as-of", "2026-12-28", *args, "--json").stdout)

    def test_installed_subtree_is_self_contained(self):
        for host, dot in (("codex", ".agents"), ("claude", ".claude"), ("cursor", ".cursor"), ("grok", ".grok")):
            directory = self.project / host / "project with spaces"
            directory.mkdir(parents=True)
            self.cmd("install.py", host, directory)
            target = directory / dot / "skills"
            self.assertEqual(len(list(target.glob("*/SKILL.md"))), 13)
            runner = target / "gtm/scripts/gtm.py"
            data = json.loads(self.cmd(runner, "demo", "--json").stdout)
            self.assertEqual(data["check"]["counts"]["review"], 3)
            self.assertEqual(data["preview"]["after"]["review"], 2)
            self.assertEqual(len(json.loads(self.cmd(runner, "plays").stdout)), 3)
            self.assertFalse((directory / ".gtm").exists())

    def test_reject_conflicts_and_symlinks(self):
        self.cmd("install.py", "codex", ".", "--dry-run")
        self.assertFalse((self.project / ".agents").exists())
        existing = self.project / ".agents/skills/gtm"
        existing.mkdir(parents=True)
        guide = existing / "SKILL.md"
        guide.write_text("original")
        self.cmd("install.py", "codex", ".", ok=False)
        self.assertEqual(guide.read_text(), "original")
        self.assertEqual(len(list(existing.parent.iterdir())), 1)
        (self.project / ".claude").symlink_to(self.project / ".agents", target_is_directory=True)
        self.cmd("install.py", "claude", ".", ok=False)

    def test_setup_writes_private_files_and_refuses_existing(self):
        self.gtm("init", "--company", "Example")
        base = self.project / ".gtm"
        self.assertEqual((base / ".gitignore").read_text().strip(), "*")
        self.cmd("gtm.py", "init", "--company", "Another", ok=False)
        self.assertEqual(self.gtm("status")["company"], "Example")
        self.gtm("new", "pilot", "--template", "warm-intro")
        self.assertEqual(self.gtm("status")["campaigns"][0]["play"], "warm-intro")
        self.cmd("gtm.py", "check", "pilot", ok=False)
        self.cmd("gtm.py", "new", "pilot", ok=False)
        self.cmd("gtm.py", "new", "../../outside", ok=False)

    def test_full_replay_from_the_command_line(self):
        self.gtm("demo", "--save", "gtm-demo")
        def run(*args):
            return self.gtm("-w", "gtm-demo", *args)
        args = ["next-wave", "--rule", "max_signal_days", "--value", "14",
                "--why", "Prefer recent hiring signals", "--evidence", "operator:pilot-debrief"]
        result = run("preview", *args)
        self.assertEqual(result["changed"][0]["id"], "birch")
        self.assertFalse(run("recall")["lessons"])
        run("keep", *args, "--expect", result["preview"], "--by", "Demo reviewer")
        checked = run("check", "next-wave")
        self.assertEqual(checked["counts"]["review"], 2)
        receipt = run("handoff", "next-wave", "--expect", checked["revision"])
        self.assertTrue(Path(receipt["file"]).exists())
        self.assertEqual(receipt["sent"], 0)
        run("new", "third-wave", "--from", "next-wave")
        self.assertEqual(len(run("status")["campaigns"]), 3)
        self.assertEqual(run("review", "first-wave")["mature"], 4)
        self.assertEqual(self.gtm("seo", "gtm-demo/search/pages.csv")["pages"][0]["ctr"], 1.0)
        self.assertEqual(self.gtm("inspect", "gtm-demo/search/territories.html", "--url",
                                  "https://harborline.example/territories")["inspect"], ["noindex_in_meta"])
        g = self.gtm("geo", "gtm-demo/search/answers.csv", "--domain", "harborline.example", "--brand", "Harborline")
        self.assertEqual(g["groups"][0]["citations"]["of"], 3)

    def test_manifests_and_links(self):
        read = lambda path: json.loads((ROOT / path).read_text())
        spec = read("plugin.json")
        for path in (".claude-plugin/plugin.json", ".cursor-plugin/plugin.json", ".claude-plugin/marketplace.json"):
            obj = read(path)
            if "plugins" in obj:
                obj = obj["plugins"][0]
            self.assertEqual(obj["version"], spec["version"])
            self.assertEqual(obj["name"], spec["name"])
        for f in ROOT.rglob("*.md"):
            if ".gtm" in f.parts:
                continue
            for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", f.read_text(encoding="utf-8")):
                if link.startswith(("https://", "http://", "#")):
                    continue
                target = (f.parent / link.split("#", 1)[0]).resolve()
                self.assertIn(ROOT, target.parents)
                self.assertTrue(target.exists(), f"{f.name} links to missing file {target}")

    def test_demo_matches_runner(self):
        built = build_demo.build()
        self.assertEqual(built, (ROOT / "DEMO.html").read_text(encoding="utf-8"))
        self.assertNotIn(str(ROOT), built)
        self.assertNotIn("workspace_id", built)
        self.assertIn("connect-src 'none'", built)
        data = build_demo.data()
        self.assertEqual(len(data["cases"]), 9)
        self.assertEqual(data["cases"]["14-75"]["rows"]["birch"][0], "hold")
        self.assertEqual(data["cases"]["30-75"]["rows"]["birch"][0], "review")
        self.assertEqual(data["cases"]["30-100"]["cost"], 100)
