"""Frozen handoffs and observed, windowed outcomes. No inference from unsent drafts."""
from datetime import timedelta
from core import (OUTCOMES, count, day, fingerprint, folder, load, require, rows,
                  save, slug)


def handoff(base, config, name, plan, expected):
    path = folder(base, name)
    require(expected == plan["revision"], "The campaign changed. Run check again and read the new decisions.")
    require(plan["packet"], "Nothing reached human review. See the draft and hold reasons.")
    require(not rows(path / "outcomes.csv", OUTCOMES), "Start with an empty outcomes file for a new handoff.")
    frozen = {"workspace_id": config["workspace_id"], "campaign": name, "as_of": plan["as_of"],
              "revision": plan["revision"], "brief": load(path / "brief.json"),
              "status": "HUMAN REVIEW ONLY. No outreach has been sent or authorized.",
              "packet": plan["packet"], "rules": plan["rules"], "warnings": plan["warnings"],
              "signal_days": plan["signal_days"]}
    frozen["checksum"] = fingerprint(frozen)
    target = path / "handoff.json"
    require(not target.exists(), "This campaign already has a handoff. Fork a new campaign with new --from.")
    save(target, frozen)
    return {"file": str(target), "review_count": len(frozen["packet"]), "sent": 0,
            "warnings": frozen["warnings"], "status": frozen["status"]}


def snapshot(base, config, name):
    frozen = load(folder(base, name) / "handoff.json")
    checksum = frozen.pop("checksum", None)
    require(fingerprint(frozen) == checksum, f"{name} handoff changed. Restore the original snapshot.")
    require(frozen["workspace_id"] == config["workspace_id"] and frozen["campaign"] == name,
            "The handoff belongs to another workspace or campaign.")
    return frozen


def ledger(base, config, name, as_of):
    frozen = snapshot(base, config, name)
    start = day(frozen["as_of"])
    require(start <= as_of, "Review date precedes the handoff.")
    contacts = {item["id"]: item for item in frozen["packet"]}
    events = {}
    for entry in rows(folder(base, name) / "outcomes.csv", OUTCOMES):
        key = slug(entry["id"])
        require(key in contacts and key not in events, f"{name}: unknown or repeated outcome ID {key!r}.")
        sent, through = day(entry["contacted_on"]), day(entry["tracked_through"])
        require(start <= sent <= through <= as_of, f"{key}: check handoff, contact and tracking dates.")
        record = {"sent": sent, "through": through,
                  "amount": count(entry["spent_cents"], "spent_cents") if entry["spent_cents"] else None}
        for metric in ("reply", "positive", "held"):
            raw = entry[metric + "_on"]
            at = day(raw) if raw else None
            require(at is None or sent <= at <= through, f"{key}: {metric} outside the observation period.")
            record[metric] = at
        if record["positive"]:
            require(record["reply"] and record["reply"] <= record["positive"],
                    f"{key}: a positive reply needs its first reply date.")
        events[key] = record
    return frozen, contacts, events


def ratio(a, b):
    return {"count": a, "of": b, "percent": round(100 * a / b, 2) if b else None}


def review(base, config, name, as_of):
    frozen, contacts, events = ledger(base, config, name, as_of)
    brief = frozen["brief"]
    window = brief["window_days"]
    mature, pending, incomplete = [], [], []
    for key, record in events.items():
        if (record["through"] - record["sent"]).days >= window:
            mature.append(key)
        elif (as_of - record["sent"]).days < window:
            pending.append(key)
        else:
            incomplete.append(key)
    def score(keys):
        return {metric: ratio(sum(bool(events[k][metric] and
                                (events[k][metric] - events[k]["sent"]).days <= window) for k in keys),
                             len(keys)) for metric in ("reply", "positive", "held")}
    by_route = {}
    for route in sorted(set(item["route"] for item in contacts.values())):
        by_route[route] = score([k for k in mature if contacts[k]["route"] == route])
    known_spend = [r["amount"] for r in events.values() if r["amount"] is not None]
    metrics = score(mature)
    primary = brief["primary"]
    threshold = brief["review_after"]
    stale = [k for k, event in events.items() if
             (event["sent"] - day(contacts[k]["observed_on"])).days > frozen["signal_days"]]
    warnings = []
    if len(contacts) < threshold:
        warnings.append(f"Frozen packet has {len(contacts)} people. This wave alone cannot reach {threshold}.")
    if stale:
        warnings.append("Some signals expired between handoff and actual contact. Check eligibility at action time.")
    if not events:
        decision = "No contacts logged. A draft is not an exposure."
    elif incomplete:
        decision = "Update incomplete tracking before interpreting results."
    elif len(mature) < threshold:
        decision = "Too early for the planned review. Inspect execution and keep collecting outcomes."
    else:
        decision = "Review checkpoint reached. Check the mix and propose one change. No causal winner inferred."
    return {"campaign": name, "as_of": as_of.isoformat(), "revision": frozen["revision"],
            "hypothesis": brief["hypothesis"], "review_packet": len(contacts),
            "contacted": len(events), "unlogged": sorted(contacts.keys() - events.keys()),
            "window_days": window, "pending": sorted(pending), "incomplete": sorted(incomplete),
            "due_dates": {k: (events[k]["sent"] + timedelta(days=window)).isoformat() for k in pending},
            "stale_at_contact": sorted(stale), "warnings": warnings,
            "mature": len(mature), "primary": primary, "metrics": metrics, "routes": by_route,
            "currency": brief["currency"], "known_spend_cents": sum(known_spend) if known_spend else None,
            "missing_spend": len(events) - len(known_spend), "review_after": threshold, "decision": decision}


def recheck(base, config, name, as_of, current):
    """Only show unchanged drafts that still qualify. Never backfill a frozen packet."""
    frozen, old, events = ledger(base, config, name, as_of)
    same_brief = frozen["brief"] == load(folder(base, name) / "brief.json")
    now = {r["id"]: r for r in current["packet"]}
    flags = {r["id"]: r["reasons"] for r in current["decisions"]}
    keep, held = [], []
    for key, original in old.items():
        if key in events:
            reasons = ["already_contacted"]
        elif not same_brief:
            reasons = ["brief_changed"]
        elif key not in now:
            reasons = flags.get(key, ["missing_from_current_roster"])
        elif original != now[key]:
            reasons = ["draft_or_evidence_changed"]
        elif (as_of - day(original["observed_on"])).days > frozen["signal_days"]:
            reasons = ["expired_under_original_window"]
        else:
            keep.append(original)
            continue
        held.append({"id": key, "reasons": reasons})
    return {"campaign": name, "as_of": as_of.isoformat(), "original_count": len(old),
            "still_for_review": keep, "withheld": held,
            "status": "Review only. Confirm current permissions and evidence before acting. This check sent nothing."}
