"""Read a saved account ranking. Emit a research queue, never a cleared audience."""
from collections import Counter
import json
import re
from core import clean, domain, filled, load, reject_duplicates, require


def unpack(path):
    item = load(path)
    require(not item.get("error"), "The saved response reports an error.")
    item = item.get("result", item)
    require(isinstance(item, dict) and not item.get("isError") and not item.get("refused"),
            "The saved tool did not return usable data.")
    if "content" in item:
        parts = item["content"]
        require(isinstance(parts, list) and len(parts) == 1 and isinstance(parts[0], dict)
                and parts[0].get("type") == "text", "Expected one text result containing a JSON object.")
        item = json.loads(parts[0].get("text", ""), object_pairs_hook=reject_duplicates)
    require(isinstance(item, dict) and not item.get("error") and not item.get("refused")
            and isinstance(item.get("accounts"), list), "Expected a saved ranking with an accounts list.")
    return item


def shortlist(path):
    source = unpack(path)
    records, parties = [], Counter()
    restricted = set()
    for group in ("left_out_by_choice", "off_the_list"):
        require(isinstance(source.get(group, []), list), "Unexpected exclusion format.")
        for item in source.get(group, []):
            require(isinstance(item, dict), "Unexpected exclusion record.")
            try:
                restricted.add(domain(item.get("domain")))
            except ValueError:
                # A name-only exclusion cannot be reconciled by guessing a host.
                continue
    for pos, entry in enumerate(source["accounts"], start=1):
        require(isinstance(entry, dict), f"Invalid account at position {pos}.")
        flags = []
        try:
            host = domain(entry.get("domain"))
        except ValueError:
            host = None
        through = entry.get("go_through") or {}
        why = entry.get("why", [])
        require(isinstance(through, dict) and isinstance(why, list) and all(isinstance(s, str) for s in why),
                f"Unexpected evidence at position {pos}.")
        person_id = through.get("person_id")
        if not (isinstance(person_id, str) and re.fullmatch(r"[a-zA-Z0-9_-]{1,63}", person_id)):
            person_id = None
        else:
            parties[person_id] += 1
        if host is None:
            flags.append("unresolved_domain")
        if not person_id:
            flags.append("missing_contact_id")
        if clean(entry.get("icp", "")) != "fit":
            flags.append("confirm_fit")
        if not any(filled(v) for v in why):
            flags.append("missing_account_evidence")
        if any(re.match(r"^open deal(?:\s|\(|$)", clean(r)) for r in why):
            flags.append("open_deal")
        if host and host in restricted:
            flags.append("check_existing_exclusion")
        records.append({"position": pos, "domain": host, "source_person_id": person_id,
                        "evidence_items": sum(filled(s) for s in why),
                        "action": "skip" if "open_deal" in flags or "check_existing_exclusion" in flags else "hold",
                        "reasons": flags + ["verify_current_status_and_permission"]})
    for r in records:
        if parties[r["source_person_id"]] > 1:
            r["reasons"].append("ambiguous_contact")
    return {"read": len(records), "eligible_for_outreach": 0, "records": records,
            "next": "Match IDs with your private roster. Verify fit, role, signal, dates, ownership, permissions and suppression before drafting.",
            "limits": "Read only. A ranking is a research lead. Missing exclusions and undetected open deals may remain."}
