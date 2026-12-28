"""Select one contact per account, plan cost and lint drafts. No vendor calls."""
import re
from collections import Counter
from core import (AUDIENCE, BLOCKS, DECISIONS, OUTCOMES, VERSION, clean, day, domain, filled,
                  fingerprint, folder, load, require, rows, slug, validate_brief)
from results import ledger

PRIORITY = {"intro": 0, "direct": 1, "email": 2}
ACTIONS = ("exclude_segment", "max_signal_days", "avoid_phrase", "note")


def validate_rule(action, value):
    require(action in ACTIONS, f"Choose one of {', '.join(ACTIONS)}.")
    require(filled(value) and len(value) <= 500, "Provide a short rule value.")
    if action == "max_signal_days":
        require(re.fullmatch(r"[1-9][0-9]{0,3}", value), "max_signal_days expects a positive day count.")


def memories(base, config):
    saved = load(base / "lessons.json", list)
    seen = set()
    for entry in saved:
        require(isinstance(entry, dict) and entry.get("workspace_id") == config["workspace_id"],
                "Unrecognized lesson or another company's memory.")
        slug(entry.get("play"))
        validate_rule(entry.get("action"), entry.get("value"))
        require(entry.get("status") in ("active", "retired"), "Unsupported lesson status.")
        require(filled(entry.get("id")) and entry["id"] not in seen, "Lesson IDs must be unique.")
        seen.add(entry["id"])
    return saved


def history(base, config, name, as_of):
    people, companies, last = set(), set(), {}
    for block in rows(base / "blocks.csv", BLOCKS):
        require(block["kind"] in ("id", "domain") and filled(block["source"]), "Check blocks.csv kind and source.")
        if block["kind"] == "id":
            people.add(slug(block["value"]))
        else:
            companies.add(domain(block["value"]))
    for path in sorted((base / "campaigns").iterdir()):
        if path.name.startswith("."):
            continue
        path = folder(base, path.name)
        for row in rows(path / "audience.csv", AUDIENCE):
            if clean(row["opt_out"]) not in ("no", "unknown", ""):
                people.add(slug(row["id"]))
        if path.name == name or not rows(path / "outcomes.csv", OUTCOMES):
            continue
        _, contacts, events = ledger(base, config, path.name, as_of)
        for key, event in events.items():
            for kind, value in (("id", key), ("domain", contacts[key]["domain"])):
                k = kind, value
                last[k] = max(last.get(k, event["sent"]), event["sent"])
    return people, companies, last


def lint(draft, row, config, terms):
    if not isinstance(draft, dict):
        return ["draft_format"]
    message, proof_id = draft.get("message"), draft.get("proof_id")
    errors = []
    if not filled(message):
        return ["missing_message"]
    if draft.get("route") != row["route"]:
        errors.append("route_changed")
    if set(draft) != {"message", "route", "proof_id", "source"}:
        errors.append("draft_fields")
    if draft.get("source") != row["source"]:
        errors.append("signal_ref_changed")
    proof = config["proof"].get(proof_id) if isinstance(proof_id, str) else None
    if not proof:
        errors.append("unknown_proof")
    if re.search(r"\{\{?|\}\}?|\[[^\]]+\]|<[^>]+>|\b(?:TODO|TBD|FIRST_NAME)\b", message, re.I):
        errors.append("placeholder")
    if any(clean(t) in clean(message) for t in terms):
        errors.append("previously_rejected_phrase")
    # Reject unsourced numerical claims even when a real proof ID was attached.
    tokens = r"(?<![\w.])\d+(?:[.,]\d+)*(?:%|x|\+)?"
    support = row["signal"] + " " + (proof["text"] if proof else "")
    if set(re.findall(tokens, message.lower())) - set(re.findall(tokens, support.lower())):
        errors.append("number_needs_source")
    if len(message.split()) > 120:
        errors.append("over_120_words")
    return errors


def plan(base, config, name, as_of, candidate=None):
    path = folder(base, name)
    brief = load(path / "brief.json")
    validate_brief(config, brief, as_of)
    audience = rows(path / "audience.csv", AUDIENCE)
    drafts = load(path / "drafts.json")
    require(audience, "No audience rows yet. Add verified candidates or run the fictional demo.")
    ids = [slug(r["id"]) for r in audience]
    require(len(set(ids)) == len(ids), "Repeated contact ID. Resolve the duplicate before checking.")
    require(set(drafts).issubset(ids), "Draft references an unknown contact. Check the join.")
    blocks, excluded_domains, last = history(base, config, name, as_of)
    rules = [m for m in memories(base, config) if m["status"] == "active" and m["play"] == brief["play"]]
    if candidate:
        validate_rule(candidate["action"], candidate["value"])
        rules.append(candidate)
    def values(action):
        return {clean(m["value"]) for m in rules if m["action"] == action}
    window = min([brief["signal_days"]] + [int(v) for v in values("max_signal_days")])
    eligible_roles = {clean(v) for v in brief["roles"]}
    eligible_segments = {clean(v) for v in brief["segments"]}
    rejected = values("exclude_segment")
    terms = values("avoid_phrase")
    decisions, candidates, packet = {}, [], []

    def mark(row, action, *reason):
        decisions[row["id"]] = {"id": row["id"], "domain": row["domain"], "action": action,
                                "route": row["route"], "reasons": list(reason)}

    # A CRM export can repeat the account on multiple people with different states.
    # Carry the most protective account state and any recent touch across its rows.
    protected, uncertain = set(), set()
    for row in audience:
        try:
            company = domain(row["domain"])
        except ValueError:
            continue
        if clean(row["state"]) in ("customer", "partner", "active_deal", "competitor"):
            protected.add(company)
        if clean(row["last_touch"]) != "none":
            try:
                date = day(row["last_touch"])
                last[("domain", company)] = max(date, last.get(("domain", company), date))
            except ValueError:
                uncertain.add(company)

    for row in audience:
        k = row["id"]
        for field in ("state", "route", "opt_out", "email_status", "route_ok", "share_ok"):
            row[field] = clean(row[field])
        if k in blocks or row["opt_out"] == "yes":
            mark(row, "skip", "blocked_id")
            continue
        try:
            d = row["domain"] = domain(row["domain"])
        except ValueError:
            mark(row, "hold", "check_domain")
            continue
        if d in excluded_domains:
            mark(row, "skip", "blocked_domain")
        elif row["state"] in ("customer", "partner", "active_deal", "competitor"):
            mark(row, "skip", row["state"])
        elif d in protected:
            mark(row, "skip", "protected_account")
        elif d in uncertain:
            mark(row, "hold", "check_dates")
        elif row["state"] != "prospect" or row["opt_out"] != "no":
            mark(row, "hold", "check_state_or_opt_out")
        elif not all(filled(row[i]) for i in ("segment", "role")):
            mark(row, "hold", "unknown_fit")
        elif clean(row["segment"]) in rejected:
            mark(row, "skip", "learned_exclusion")
        elif clean(row["role"]) not in eligible_roles or clean(row["segment"]) not in eligible_segments:
            mark(row, "skip", "outside_brief")
        elif not filled(row["signal"]) or not filled(row["source"]):
            mark(row, "hold", "missing_evidence")
        elif row["route"] not in PRIORITY or row["route_ok"] != "yes":
            mark(row, "hold", "check_route_permission")
        elif row["route"] not in brief["routes"]:
            mark(row, "hold", "route_outside_play")
        elif row["route"] == "intro" and not filled(row["via"]):
            mark(row, "hold", "missing_introducer")
        else:
            try:
                obs = day(row["observed_on"])
                touched = day(row["last_touch"]) if clean(row["last_touch"]) != "none" else None
            except ValueError:
                mark(row, "hold", "check_dates")
                continue
            age = (as_of - obs).days
            previous = [d0 for d0 in (touched, last.get(("id", k)), last.get(("domain", d))) if d0]
            if age < 0 or any(date > as_of for date in previous):
                mark(row, "hold", "future_date")
            elif age > window:
                mark(row, "hold", "stale_signal")
            elif any((as_of - date).days < brief["cooldown_days"] for date in previous):
                mark(row, "hold", "recent_contact")
            elif row["route"] == "email" and row["email_status"] != "verified":
                if row["email_status"] == "missing" and row["share_ok"] == "yes":
                    candidates.append((3, age, k, row))
                else:
                    mark(row, "hold", "verify_address_or_sharing")
            else:
                candidates.append((PRIORITY[row["route"]], age, k, row))

    chosen, enrich, planned = set(), [], 0
    proposed = 0
    providers = brief["providers"]
    prices = [v["max_cents"] for v in providers]
    unit = sum(prices) if prices and None not in prices else None
    for priority, age, k, row in sorted(candidates):
        d = row["domain"]
        if d in chosen:
            mark(row, "hold", "another_route_at_account")
            continue
        if proposed >= brief["pilot_limit"]:
            mark(row, "hold", "pilot_limit")
            continue
        if priority == 3:
            if unit is None:
                mark(row, "hold", "no_cost_ceiling")
                continue
            if planned + unit > brief["budget_cents"]:
                mark(row, "hold", "over_enrichment_budget")
                continue
            planned += unit
            enrich.append(k)
            mark(row, "enrich", "missing_verified_email")
        elif k not in drafts:
            mark(row, "draft", "needs_draft")
        else:
            errors = lint(drafts[k], row, config, terms)
            if errors:
                mark(row, "revise", *errors)
            else:
                mark(row, "review", "human_check_required")
                draft = drafts[k]
                packet.append({key: row[key] for key in
                               ("id", "domain", "role", "route", "via", "signal", "source", "observed_on")})
                packet[-1].update({"message": draft["message"], "proof_id": draft["proof_id"],
                                   "proof": config["proof"][draft["proof_id"]]})
        proposed += 1
        chosen.add(d)

    counts = Counter(item["action"] for item in decisions.values())
    warnings = []
    if proposed < brief["review_after"]:
        warnings.append(f"Only {proposed} potential contacts for a checkpoint of {brief['review_after']}. "
                        "This roster cannot reach that checkpoint even if every draft and lookup succeeds.")
    elif len(packet) < brief["review_after"]:
        warnings.append(f"Only {len(packet)} reviewable now for a checkpoint of {brief['review_after']}. "
                        "A handoff now would freeze a smaller cohort.")
    if (path / "handoff.json").exists():
        warnings.append("Already frozen. This is a fresh check, not a replacement handoff.")
    result = {"campaign": name, "play": brief["play"], "as_of": as_of.isoformat(), "total": len(audience),
              "warnings": warnings,
              "counts": {key: counts[key] for key in DECISIONS}, "signal_days": window,
              "rules": [r["id"] for r in rules], "decisions": [decisions[k] for k in sorted(decisions)],
              "enrichment": {"ids": enrich, "providers": [p["name"] for p in providers],
                             "currency": brief["currency"], "per_contact_max_cents": unit,
                             "planned_max_cents": planned, "budget_cents": brief["budget_cents"],
                             "spent_cents": 0}, "packet": packet,
              "status": "Review only. No sending, external lookup, payment or publication."}
    result["revision"] = fingerprint([VERSION, config, brief, audience, drafts, rules,
                                      sorted(blocks), sorted(excluded_domains), result])
    return result
