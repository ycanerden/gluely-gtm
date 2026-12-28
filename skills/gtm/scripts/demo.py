"""Synthetic fixtures only. Dates are relative to the chosen demonstration day."""
from datetime import timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from campaign import plan
from core import AUDIENCE, OUTCOMES, default_brief, init, new_campaign, save, table, workspace
from learning import preview
from results import handoff, review
from visibility import ANSWERS, PAGES, geo, inspect_html, seo

DEMO_RULE = ("max_signal_days", "14", "Only use hiring signals from the last two weeks.", "operator:pilot-debrief")


def example(base, today, *, starter=False):
    def ago(age):
        return (today - timedelta(days=age)).isoformat()

    base = init(base, "Harborline · fictional sandbox")
    _, cfg = workspace(base)
    cfg.update(offer="A one-page checklist for handing new sales territories to a rep.",
               voice="Plain, specific and short. Ask permission to share the checklist.",
               proof={"checklist": {"text": "The checklist covers account owners, open deals and the next step.",
                                     "source": "product:checklist-v1", "on": ago(90)}})
    save(base / "company.json", cfg, replace=True)
    brief = dict(default_brief("new-territory"), hypothesis="Sales operations teams hiring in a second region will ask for a territory checklist.",
                 segments=["B2B software"], roles=["Head of Sales", "Sales Ops"],
                 ask="May I share the checklist?", primary="held", window_days=14, review_after=8,
                 budget_cents=75, providers=[{"name": "Finder A", "max_cents": 20},
                                             {"name": "Verifier B", "max_cents": 30}])

    def contact(key, age=4, **other):
        row = dict(id=key, domain=f"{key}.example", segment="B2B software", role="Sales Ops",
                   state="prospect", opt_out="no", route="email", via="", route_ok="yes",
                   email_status="verified", share_ok="no", signal="The company lists a sales role in a second region.",
                   source=f"https://{key}.example/jobs/sales", observed_on=ago(age), last_touch="none")
        row.update(other)
        return row

    def draft(row, message):
        return {"message": message, "route": row["route"], "source": row["source"], "proof_id": "checklist"}

    if not starter:
        # An earlier handoff gives the operator an honest, small cohort to examine.
        previous = [contact(key, 36) for key in ("atlas", "brook", "cove", "drift", "estuary", "field")]
        previous[0].update(route="direct", email_status="na")
        previous[2].update(route="direct", email_status="na")
        previous_drafts = {r["id"]: draft(r, "I saw the sales role in a second region. Would a territory handoff checklist be useful?") for r in previous}
        earlier = new_campaign(base, "first-wave", audience=previous, drafts=previous_drafts, brief=brief)
        launch = today - timedelta(days=30)
        first = plan(base, cfg, earlier.name, launch)
        handoff(base, cfg, earlier.name, first, first["revision"])
        events = [
            {"id": "atlas", "contacted_on": ago(29), "tracked_through": ago(0), "reply_on": ago(28),
             "positive_on": ago(28), "held_on": ago(20), "spent_cents": 0},
            {"id": "brook", "contacted_on": ago(28), "tracked_through": ago(0), "spent_cents": 20},
            {"id": "cove", "contacted_on": ago(28), "tracked_through": ago(0), "reply_on": ago(23), "spent_cents": 0},
            {"id": "drift", "contacted_on": ago(27), "tracked_through": ago(0), "spent_cents": 30},
            {"id": "estuary", "contacted_on": ago(3), "tracked_through": ago(0), "reply_on": ago(1), "spent_cents": 20}]
        # Replace the empty header only inside this newly created fictional workspace.
        (earlier / "outcomes.csv").unlink()
        table(earlier / "outcomes.csv", OUTCOMES, events)

    audience = [
        contact("alder", route="intro", via="Lena", email_status="na", role="Head of Sales",
                signal="Alder lists its first regional sales lead in Spain."),
        contact("alder-alt", domain="alder.example", source="https://alder.example/jobs/sales"),
        contact("birch", 23, route="direct", email_status="na"),
        contact("cedar", 8),
        contact("dune", 6, email_status="missing", share_ok="yes"),
        contact("elm", 9, email_status="missing", share_ok="yes"),
        contact("fennel", route_ok="unknown"),
        contact("grove", 46),
        contact("heath", opt_out="yes"),
        contact("indigo", state="customer"),
        contact("juniper", segment="Retail"),
        contact("kelp", source=""),
        contact("linden", 5),
        contact("maple", 2, route="direct", email_status="na"),
        contact("north", domain="field.example", last_touch=ago(6))]
    by_id = {r["id"]: r for r in audience}
    drafts = {
        "alder": draft(by_id["alder"], "Lena, Alder is hiring its first regional sales lead in Spain. Would you be comfortable asking if their team wants our territory handoff checklist?"),
        "birch": draft(by_id["birch"], "I saw the sales role in a second region. How are you handing over open deals? Happy to share our checklist if useful."),
        "cedar": draft(by_id["cedar"], "I saw the sales opening in a second region. We made a checklist for moving open deals between reps. Would you like a copy?"),
        "maple": draft(by_id["maple"], "New sales region? Our checklist increases revenue by 73%. Want it?")}
    if starter:
        # Keep source files separate. The operator chooses what to import at each turn.
        new_campaign(base, "pilot", brief=brief)
        inputs = base / "inputs"
        inputs.mkdir()
        table(inputs / "leads.csv", AUDIENCE, audience)
        save(inputs / "maple.json", {"maple": drafts["maple"]})
        return base, cfg

    new_campaign(base, "next-wave", audience=audience, drafts=drafts, brief=brief)

    samples = base / "search"
    samples.mkdir()
    table(samples / "pages.csv", PAGES, [
        dict(zip(PAGES, ("https://harborline.example/territories", 12, 1200, 6.2))),
        dict(zip(PAGES, ("https://harborline.example/handoffs", 27, 600, 5.8))),
        dict(zip(PAGES, ("https://harborline.example/", 105, 700, 1.2)))])
    (samples / "territories.html").write_text(
        '<!doctype html><html lang="en"><head><title>Territory handoff checklist</title>'
        '<meta name="robots" content="noindex"><link rel="canonical" href="/territories"></head>'
        '<body><h1>Hand a sales territory to a new rep</h1><a href="/handoffs">Steps</a></body></html>\n',
        encoding="utf-8")
    captures = [
        ("Harborline offers a checklist.", "https://harborline.example/territories"),
        ("Consider Harborline.", "https://other.example/roundup"),
        ("Start by assigning an owner.", "none"),
        ("Start with open deals.", "unknown")]
    table(samples / "answers.csv", ANSWERS, [
        dict(zip(ANSWERS, (f"run-{i}", ago(1), "Fictional search", "snapshot-1", "en-GB", "web",
                           "What belongs on a sales territory handoff checklist?", answer, refs,
                           f"fixture:answer-{i}"))) for i, (answer, refs) in enumerate(captures, 1)])
    return base, cfg


def demo(as_of, keep_at=None):
    if keep_at is None:
        with TemporaryDirectory() as temporary:
            return demo(as_of, Path(temporary) / "try") | {"workspace": "temporary · no files retained"}
    base, cfg = example(keep_at, as_of)
    samples = base / "search"
    return {"example": "Fictional data only. No external actions.", "workspace": str(base),
            "check": plan(base, cfg, "next-wave", as_of),
            "review": review(base, cfg, "first-wave", as_of),
            "preview": preview(base, cfg, "next-wave", as_of, *DEMO_RULE),
            "seo": seo(samples / "pages.csv"),
            "inspect": inspect_html(samples / "territories.html", "https://harborline.example/territories"),
            "geo": geo(samples / "answers.csv", "Harborline", "harborline.example", as_of)}


def practice(as_of, new_dir):
    base, _ = example(new_dir, as_of, starter=True)
    return {"example": "Fictional practice only. No external actions.", "as_of": as_of.isoformat(),
            "workspace": str(base), "campaign": "pilot", "audience_count": 0,
            "inputs": ["inputs/leads.csv", "inputs/maple.json"],
            "next": "Read campaigns/pilot/brief.json. The roster and drafts are empty."}
