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

    def test_check_repeat_install_and_detect_edits(self):
        for host in ("codex", "claude", "cursor", "grok"):
            destination = self.project / host
            destination.mkdir()
            self.cmd("install.py", host, destination, "--check", ok=False)
            self.assertEqual(list(destination.iterdir()), [])
            self.cmd("install.py", host, destination)
            root = next(destination.iterdir()) / "skills"
            guide = root / "gtm/SKILL.md"
            original = guide.stat().st_mtime_ns
            (root / "unrelated").mkdir()
            (root / "unrelated/notes.txt").write_text("private")
            (root / "gtm/.DS_Store").write_text("cache")
            for flags in ([], ["--check"], ["--dry-run"]):
                result = self.cmd("install.py", host, destination, *flags)
                self.assertIn("Verified 13 skills", result.stdout)
                self.assertEqual(original, guide.stat().st_mtime_ns)
            guide.write_text("local edits")
            for flags in ([], ["--check"]):
                result = self.cmd("install.py", host, destination, *flags, ok=False)
                self.assertIn("Different files", result.stderr)
                self.assertEqual(guide.read_text(), "local edits")
                self.assertEqual((root / "unrelated/notes.txt").read_text(), "private")

    def test_check_rejects_missing_folder_extra_files_and_symlinks(self):
        self.cmd("install.py", "codex", ".")
        root = self.project / ".agents/skills"
        extra = root / "gtm/scripts/other.py"
        extra.write_text("pass")
        self.cmd("install.py", "codex", ".", "--check", ok=False)
        extra.rename(self.project / "other.py")
        (root / "gtm-learn").rename(self.project / "saved")
        partial = self.cmd("install.py", "codex", ".", ok=False)
        self.assertIn("Missing gtm-learn", partial.stderr)
        self.assertFalse((root / "gtm-learn").exists())
        (root / "gtm-learn").symlink_to(self.project / "saved", target_is_directory=True)
        self.cmd("install.py", "codex", ".", "--check", ok=False)
        self.assertTrue((root / "gtm-learn").is_symlink())

    def test_distribution_commands_and_community_links(self):
        readme = (ROOT / "README.md").read_text()
        demo = (ROOT / "DEMO.html").read_text()
        for start in ("npx skills add ", "codex plugin marketplace add ", "/plugin install ",
                      "/add-plugin ", "grok plugin install "):
            commands = [line for line in readme.splitlines() if line.startswith(start)]
            self.assertEqual(len(commands), 1)
            self.assertIn(commands[0], demo)
        for template in ("play.yml", "bug.yml"):
            self.assertIn("issues/new?template=" + template, readme)
            self.assertTrue((ROOT / ".github/ISSUE_TEMPLATE" / template).is_file())

    def test_incomplete_download_never_gets_copied(self):
        partial = self.project / "partial"
        (partial / "skills/gtm").mkdir(parents=True)
        (partial / "install.py").write_bytes((ROOT / "install.py").read_bytes())
        (partial / "skills/gtm/SKILL.md").write_text("only one skill")
        failed = self.cmd(partial / "install.py", "cursor", ".", ok=False)
        self.assertIn("Incomplete Gluely distribution", failed.stderr)
        self.assertFalse((self.project / ".cursor").exists())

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

    def test_from_empty_pilot_to_human_review(self):
        started = self.gtm("practice", "--save", "gtm-lab")
        self.assertEqual(started["audience_count"], 0)
        root = self.project / "gtm-lab"
        folder = root / "campaigns/pilot"
        self.assertEqual(json.loads((folder / "drafts.json").read_text()), {})
        self.assertEqual(len((folder / "audience.csv").read_text().splitlines()), 1)
        self.assertFalse((folder / "handoff.json").exists())
        self.assertFalse((self.project / ".gtm").exists())
        self.assertEqual(sorted(p.name for p in (root / "inputs").iterdir()), ["leads.csv", "maple.json"])
        self.assertEqual([p.name for p in (root / "campaigns").iterdir()], ["pilot"])
        sample = build_demo.data()
        lab = sample["practice"]
        run = lambda *args: self.gtm("-w", root, *args)
        (folder / "audience.csv").write_bytes((root / "inputs/leads.csv").read_bytes())
        initial = run("check", "pilot")
        self.assertEqual(initial["counts"], lab["counts"])
        self.assertEqual(initial["counts"]["draft"], 5)
        self.assertEqual(initial["enrichment"]["ids"], ["dune"])
        self.assertEqual(initial["enrichment"]["spent_cents"], 0)
        drafts = json.loads((root / "inputs/maple.json").read_text())
        self.assertEqual(list(drafts), ["maple"])
        drafts.update({key: sample["drafts"][key] for key in ("alder", "birch", "cedar")})
        (folder / "drafts.json").write_text(json.dumps(drafts))
        full = run("check", "pilot")
        self.assertEqual([r["id"] for r in full["packet"]], ["alder", "birch", "cedar"])
        self.assertEqual(full["counts"]["revise"], 1)
        (folder / "brief.json").write_text(json.dumps(dict(lab["brief"], signal_days=14)))
        final = run("check", "pilot")
        self.assertEqual([r["id"] for r in final["packet"]], ["alder", "cedar"])
        self.cmd("gtm.py", "-w", root, "handoff", "pilot", "--expect", full["revision"], ok=False)
        receipt = run("handoff", "pilot", "--expect", final["revision"])
        self.assertEqual(receipt["sent"], 0)
        check = run("recheck", "pilot")
        self.assertEqual(check["still_for_review"], lab["handoff"]["packet"])
        frozen = json.loads((folder / "handoff.json").read_text())
        self.assertEqual({key: frozen[key] for key in lab["handoff"]}, lab["handoff"])

    def test_practice_never_replaces_a_workspace(self):
        self.gtm("init", "--company", "Example")
        original = (self.project / ".gtm/company.json").read_bytes()
        self.cmd("gtm.py", "practice", "--save", ".gtm", ok=False)
        self.cmd("gtm.py", "-w", ".gtm", "practice", "--save", "other", ok=False)
        self.assertFalse((self.project / "other").exists())
        self.assertEqual((self.project / ".gtm/company.json").read_bytes(), original)
        self.assertFalse((self.project / ".gtm/inputs").exists())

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
