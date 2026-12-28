#!/usr/bin/env python3
"""Compile a network-free walkthrough from the actual synthetic campaign runner."""
from base64 import b64encode
from datetime import date
import json
from pathlib import Path
import sys
import tempfile
from urllib.parse import quote

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/gtm/scripts"))
from campaign import plan
from core import AUDIENCE, OUTCOMES, VERSION, day, load, rows, save
from visibility import ANSWERS
from demo import demo, practice
from results import handoff, recheck

AS_OF = date(2026, 12, 28)


def practice_run(base, examples):
    """Perform the same local edits and checks as the five practice prompts."""
    practice(AS_OF, base)
    path = base / "campaigns/pilot"
    inputs = base / "inputs"
    cfg = load(base / "company.json")
    brief = load(path / "brief.json")
    leads = (inputs / "leads.csv").read_text(encoding="utf-8")
    (path / "audience.csv").write_text(leads, encoding="utf-8")
    audience = plan(base, cfg, "pilot", AS_OF)
    # Use three representative assistant-written drafts for a repeatable replay.
    drafts_for_review = {key: examples[key] for key in ("alder", "birch", "cedar")}
    drafts_for_review.update(load(inputs / "maple.json"))
    save(path / "drafts.json", drafts_for_review, replace=True)
    drafts = plan(base, cfg, "pilot", AS_OF)
    save(path / "brief.json", dict(brief, signal_days=14), replace=True)
    final = plan(base, cfg, "pilot", AS_OF)
    receipt = handoff(base, cfg, "pilot", final, final["revision"])
    checked = recheck(base, cfg, "pilot", AS_OF, plan(base, cfg, "pilot", AS_OF))
    # Share a readable excerpt. Workspace identity and revision belong to the local run.
    frozen = load(path / "handoff.json")
    excerpt = {k: frozen[k] for k in ("campaign", "as_of", "status", "signal_days", "packet", "warnings")}
    assert [row["id"] for row in checked["still_for_review"]] == ["alder", "cedar"]
    assert checked["still_for_review"] == excerpt["packet"]
    return dict(brief=brief, leads=leads, lead_ids=[r["id"] for r in rows(path / "audience.csv", AUDIENCE)],
                counts=audience["counts"], cost=audience["enrichment"],
                before=[r["id"] for r in drafts["packet"]], sent=receipt["sent"], handoff=excerpt)


def data():
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp) / "case"
        sample = demo(AS_OF, base)
        cfg = load(base / "company.json")
        wave = base / "campaigns/next-wave"
        accounts = rows(wave / "audience.csv", AUDIENCE)
        notes = {}
        for r in accounts:
            notes[r["id"]] = {**r, "age": (AS_OF - day(r["observed_on"])).days}
        cases = {}
        path = wave / "brief.json"
        original = load(path)
        for days in (7, 14, 30):
            for budget in (0, 75, 100):
                save(path, dict(original, signal_days=days, budget_cents=budget), replace=True)
                decision = plan(base, cfg, wave.name, AS_OF)
                cases[f"{days}-{budget}"] = dict(
                    counts=decision["counts"], cost=decision["enrichment"]["planned_max_cents"],
                    rows={r["id"]: [r["action"], r["reasons"][0]] for r in decision["decisions"]})
        prior = sample["review"].copy()
        del prior["revision"]
        prior_root = base / "campaigns/first-wave"
        prior["contacts"] = rows(prior_root / "audience.csv", AUDIENCE)
        prior["events"] = rows(prior_root / "outcomes.csv", OUTCOMES)
        search = {k: sample[k] for k in ("seo", "geo", "inspect")}
        search["samples"] = rows(base / "search/answers.csv", ANSWERS)
        return {"practice": practice_run(Path(tmp) / "gtm-lab", load(wave / "drafts.json")), "cases": cases, "roster": notes, "proof": cfg["proof"]["checklist"],
                "drafts": load(wave / "drafts.json"), "previous": prior,
                "search": search}


def build():
    raw = json.dumps(data(), ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    template = (ROOT / "tools/demo-template.html").read_text(encoding="utf-8")
    fonts = ROOT / "assets/fonts"
    mark = (ROOT / "assets/icon.svg").read_text(encoding="utf-8").strip()
    # Use the same silhouette as the native app, with tint from its surroundings.
    header = mark.replace('role="img" aria-label="Gluely — Capillary"', 'id="mark" aria-hidden="true"')
    header = header.replace('fill="#1b1728"', 'fill="currentColor"')
    favicon = mark.replace("<path", "<style>@media(prefers-color-scheme:dark){path{fill:white}}</style><path")
    to_embed = {
        "__VERSION__": VERSION,
        "__FAVICON__": quote(favicon, safe=""),
        "__MARK__": header,
        "__FONT__": b64encode((fonts / "Kalam.woff2").read_bytes()).decode("ascii"),
        "__OFL__": (fonts / "OFL.txt").read_text(encoding="utf-8").replace("*/", "* /"),
        "__STYLE__": (ROOT / "tools/demo.css").read_text(encoding="utf-8"),
        "__SCRIPT__": (ROOT / "tools/demo.js").read_text(encoding="utf-8"),
        "__SAMPLE__": raw.replace("<", r"\u003c"),
    }
    for key, value in to_embed.items():
        assert template.count(key) == 1, key
        template = template.replace(key, value)
    return template


if __name__ == "__main__":
    (ROOT / "DEMO.html").write_text(build(), encoding="utf-8")
    print("Wrote DEMO.html using only the fictional example.")
