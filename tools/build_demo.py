#!/usr/bin/env python3
"""Compile a network-free walkthrough from the actual synthetic campaign runner."""
from datetime import date
import json
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/gtm/scripts"))
from campaign import plan
from core import AUDIENCE, day, load, rows, save
from demo import demo

AS_OF = date(2026, 12, 28)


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
        return {"cases": cases, "roster": notes, "proof": cfg["proof"]["checklist"],
                "drafts": load(wave / "drafts.json"), "previous": prior,
                "search": {k: sample[k] for k in ("seo", "geo", "inspect")}}


def build():
    raw = json.dumps(data(), ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    template = (ROOT / "tools/demo-template.html").read_text(encoding="utf-8")
    assert template.count("__SAMPLE__") == 1
    return template.replace("__SAMPLE__", raw.replace("<", r"\u003c"))


if __name__ == "__main__":
    (ROOT / "DEMO.html").write_text(build(), encoding="utf-8")
    print("Wrote DEMO.html using only the fictional example.")
