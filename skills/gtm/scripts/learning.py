"""Preview one rule on the same inputs before a person chooses to keep it."""
from campaign import memories, plan, validate_rule
from core import clean, filled, fingerprint, require, save, slug


def recall(base, config, play=None):
    if play is not None:
        slug(play)
    saved = memories(base, config)
    return {"company": config["company"], "play": play,
            "lessons": [e for e in saved if play is None or e["play"] == play]}


def preview(base, config, name, as_of, action, value, why, evidence):
    value = value.strip()
    validate_rule(action, value)
    require(filled(why) and filled(evidence), "Record the correction and where it came from.")
    before = plan(base, config, name, as_of)
    play = before["play"]
    saved = memories(base, config)
    existing = [m for m in saved if m["status"] == "active" and m["play"] == play
                and m["action"] == action and clean(m["value"]) == clean(value)]
    require(not existing, "This lesson is already active for this play.")
    if action == "max_signal_days":
        require(int(value) < before["signal_days"], "Choose a tighter window or retire the older rule first.")
    candidate = {"workspace_id": config["workspace_id"], "play": play, "campaign": name,
                 "on": as_of.isoformat(), "action": action, "value": value,
                 "why": why, "evidence": evidence, "status": "proposed"}
    candidate["id"] = fingerprint([candidate, before["revision"], len(saved)])
    after = plan(base, config, name, as_of, candidate)
    delta = []
    for a, b in zip(before["decisions"], after["decisions"]):
        if a != b:
            delta.append({"id": a["id"], "domain": a["domain"], "from": a["action"],
                          "to": b["action"], "reasons": b["reasons"]})
    return {"preview": candidate["id"], "lesson": candidate, "baseline": before["revision"],
            "before": before["counts"], "after": after["counts"], "changed": delta,
            "before_max_cents": before["enrichment"]["planned_max_cents"],
            "after_max_cents": after["enrichment"]["planned_max_cents"],
            "currency": before["enrichment"]["currency"],
            "state": "Preview only. No lesson saved. Notes require human interpretation."}


def keep(base, config, name, as_of, action, value, why, evidence, expected, reviewer):
    require(filled(reviewer), "Name the reviewer who chose the correction.")
    result = preview(base, config, name, as_of, action, value, why, evidence)
    require(result["preview"] == expected, "Preview differs. Re-run preview before choosing.")
    lessons = memories(base, config)
    lesson = dict(result["lesson"], status="active", reviewer=reviewer, tested_on=result["baseline"],
                  changed_ids=[v["id"] for v in result["changed"]])
    lessons.append(lesson)
    save(base / "lessons.json", lessons, replace=True)
    return {"saved": lesson["id"], "play": lesson["play"], "changed": result["changed"],
            "state": "Active in this workspace and play only. Historical handoffs remain unchanged."}


def retire(base, config, lesson_id, as_of, reviewer, why):
    require(filled(reviewer) and filled(why), "Record the reviewer and reason for retiring a rule.")
    lessons = memories(base, config)
    for entry in lessons:
        if entry["id"] == lesson_id:
            require(entry["status"] == "active", "This rule is already retired.")
            require(as_of.isoformat() >= entry["on"], "Retirement cannot precede creation.")
            entry.update(status="retired", retirement={"by": reviewer, "why": why, "on": as_of.isoformat()})
            save(base / "lessons.json", lessons, replace=True)
            return {"retired": lesson_id, "play": entry["play"]}
    raise ValueError(f"No lesson with ID {lesson_id}.")
