#!/usr/bin/env python3
"""Offline helpers for the Gluely GTM skills. No SDK, key or network needed."""
import argparse
import csv
import datetime as dt
import json
import os
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from campaign import ACTIONS, memories, plan
from core import VERSION, day, folder, init, load, new_campaign, play_library, workspace
from demo import demo, practice
from learning import keep, preview, recall, retire
from network import shortlist
from results import handoff, review, recheck
from visibility import geo, inspect_html, seo


def flags(parser):
    parser.add_argument("-w", "--workspace", default=argparse.SUPPRESS, help="Private workspace directory (default .gtm)")
    parser.add_argument("--as-of", default=argparse.SUPPRESS, metavar="YYYY-MM-DD", help="Reference day (default local today)")
    parser.add_argument("--json", action="store_true", default=argparse.SUPPRESS, help="Print structured output")


def cli():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--version", action="version", version=VERSION)
    flags(p)
    commands = p.add_subparsers(dest="command", required=True)

    def add(name, help_text, *positional):
        sub = commands.add_parser(name, help=help_text, description=help_text)
        flags(sub)
        for arg in positional:
            sub.add_argument(arg)
        return sub

    add("demo", "Walk through two fictional waves, one correction and search visibility.").add_argument(
        "--save", metavar="NEW_DIR", help="Keep the fictional workspace at a new path")
    add("practice", "Start a fictional pilot with a brief, separate sample inputs and an empty roster.").add_argument(
        "--save", required=True, metavar="NEW_DIR", help="Create a new, separate practice folder")
    add("init", "Create a new private workspace.").add_argument("--company", required=True)
    add("status", "Show the company and available campaigns.")
    add("shortlist", "Read a saved account ranking as research leads.", "file")
    add("plays", "Inspect built-in starter plays or one named play.").add_argument("play", nargs="?")
    origin = add("new", "Start a campaign without copying people or results.", "campaign").add_mutually_exclusive_group()
    origin.add_argument("--from", dest="prior")
    origin.add_argument("--template", help="Starter ID from plays")
    add("check", "Decide whom to skip, hold, enrich, draft for or review.", "campaign")
    add("handoff", "Freeze the reviewed subset locally. Never sends.", "campaign").add_argument("--expect", required=True)
    add("recheck", "Recheck frozen drafts against updated facts and recorded contacts.", "campaign")
    add("review", "Measure observed results against the frozen brief.", "campaign")
    add("recall", "Read the workspace's decisions.").add_argument("--play")
    for mode in ("preview", "keep"):
        rule = add(mode, "Replay a correction without writing." if mode == "preview"
                   else "Keep an explicitly accepted correction for this play.", "campaign")
        rule.add_argument("--rule", choices=ACTIONS, required=True)
        for flag in ("value", "why", "evidence"):
            rule.add_argument("--" + flag, required=True)
        if mode == "keep":
            rule.add_argument("--expect", required=True, help="ID from preview")
            rule.add_argument("--by", required=True, help="Reviewer who requested this decision")
    sub = add("retire", "Retire a correction, keeping its history.", "lesson")
    sub.add_argument("--by", required=True)
    sub.add_argument("--why", required=True)
    add("seo", "Triage a Search Console Pages CSV offline.", "file")
    add("inspect", "Inspect a saved HTML snapshot offline.", "file").add_argument("--url", required=True)
    sub = add("geo", "Measure observed AI mentions and citations.", "file")
    sub.add_argument("--domain", required=True)
    sub.add_argument("--brand", required=True)
    return p


def execute(args):
    as_of = day(args.as_of) if hasattr(args, "as_of") else dt.date.today()
    cmd = args.command
    root = getattr(args, "workspace", ".gtm")
    if cmd == "demo":
        return demo(as_of, args.save)
    if cmd == "practice":
        if hasattr(args, "workspace"):
            raise ValueError("Practice uses --save with a new directory. Omit --workspace.")
        return practice(as_of, args.save)
    if cmd == "shortlist":
        return shortlist(Path(args.file))
    if cmd == "plays":
        if args.play:
            return play_library(args.play)
        return [{k: p[k] for k in ("id", "name", "why")} for p in play_library()]
    if cmd == "seo":
        return seo(Path(args.file))
    if cmd == "inspect":
        return inspect_html(Path(args.file), args.url)
    if cmd == "geo":
        return geo(Path(args.file), args.brand, args.domain, as_of)
    if cmd == "init":
        return {"workspace": str(init(root, args.company)), "next": "Fill company.json with sourced claims, then run new."}
    base, cfg = workspace(root)
    if cmd == "status":
        items = []
        for f in sorted((base / "campaigns").iterdir()):
            if f.name.startswith("."):
                continue
            path = folder(base, f.name)
            items.append({"id": f.name, "play": load(path / "brief.json").get("play"),
                          "handoff": (path / "handoff.json").exists()})
        return {"company": cfg["company"], "workspace": str(base), "campaigns": items,
                "active_lessons": sum(t["status"] == "active" for t in memories(base, cfg))}
    if cmd == "new":
        target = new_campaign(base, args.campaign, args.prior, template=args.template)
        return {"folder": str(target), "next": "Read brief.json. Confirm the audience, outcomes, evidence and budget."}
    if cmd in ("check", "handoff", "recheck"):
        report = plan(base, cfg, args.campaign, as_of)
        if cmd == "check":
            return report
        if cmd == "recheck":
            return recheck(base, cfg, args.campaign, as_of, report)
        return handoff(base, cfg, args.campaign, report, args.expect)
    if cmd == "review":
        return review(base, cfg, args.campaign, as_of)
    if cmd == "recall":
        return recall(base, cfg, args.play)
    if cmd == "retire":
        return retire(base, cfg, args.lesson, as_of, args.by, args.why)
    if cmd in ("preview", "keep"):
        parts = (base, cfg, args.campaign, as_of, args.rule, args.value, args.why, args.evidence)
        return preview(*parts) if cmd == "preview" else keep(*parts, args.expect, args.by)
    raise ValueError(f"Unknown command {cmd}")


def fraction(metric):
    return f"{metric['count']}/{metric['of']}" if metric["of"] else "no observations"


def describe_packet(data):
    def display(text):
        return "".join(char if char.isprintable() else " " for char in text)

    packet = data["still_for_review"]
    print(f"{data['campaign']}  /  {data['as_of']}  /  {len(packet)} of {data['original_count']} remain for review")
    print(data["status"])
    for index, row in enumerate(packet, 1):
        target = f"via {row['via']}" if row["route"] == "intro" else row["route"]
        print()
        print(display(f"{index}. {row['domain']} · {row['role']} · {row['id']} · {target}"))
        print(display(f"   {row['signal']} ({row['observed_on']}, {row['source']})"))
        proof = row["proof"]
        print(display(f"   Product evidence  {proof['text']} ({proof['on']}, {proof['source']})"))
        print(display(f"   Draft  {row['message']}"))
    if data["withheld"]:
        print("\nWithheld from review")
        for row in data["withheld"]:
            print(f"   {row['id']}  ·  {', '.join(row['reasons'])}")


def describe_demo(data):
    plan, review, change = data["check"], data["review"], data["preview"]
    cost, first, search = plan["enrichment"], plan["packet"][0], data["geo"]["groups"][0]
    print(f"Gluely GTM  /  {plan['as_of']}  /  {data['example']}")
    print(f"\n1   What happened last time?   {review['contacted']} of {review['review_packet']} logged as contacted")
    print(f"    {fraction(review['metrics']['held'])} held a meeting in the {review['window_days']}-day window."
          f" {len(review['pending'])} pending, {len(review['unlogged'])} unlogged.")
    print("    " + review["decision"])
    for warning in review["warnings"]:
        print("    " + warning)
    print(f"\n2   Who is worth reviewing?   {plan['total']} candidates")
    print("    " + "   ".join(f"{n} {k}" for k, n in plan["counts"].items()))
    print(f"    {first['domain']} via {first['via']}  ·  {first['source']}")
    print(f"    Draft  “{first['message']}”")
    print(f"    {cost['currency']} {cost['planned_max_cents']/100:.2f} maximum enrichment"
          f" against {cost['budget_cents']/100:.2f} available. Zero spent.")
    print("\n3   What if signals had to be 14 days old or newer?")
    for diff in change["changed"]:
        print(f"    {diff['domain']}   {diff['from']} → {diff['to']}   ({', '.join(diff['reasons'])})")
    print("    Preview only. The prior handoff is unchanged.")
    print("\n4   What could the buyer find?")
    print(f"    {data['seo']['pages'][0]['url']}  ·  {data['seo']['pages'][0]['ctr']}% CTR")
    print("    Saved HTML  ·  " + ", ".join(data["inspect"]["inspect"]))
    print(f"    Brand mentions {fraction(search['mentions'])}  ·  citations {fraction(search['citations'])}"
          f"  ·  {search['unknown_citations']} citation record unknown")
    print(f"\nWorkspace  {data['workspace']}")


def main():
    args = cli().parse_args()
    os.umask(0o077)
    try:
        data = execute(args)
        if args.command == "demo" and not getattr(args, "json", False):
            describe_demo(data)
        elif args.command == "recheck" and not getattr(args, "json", False):
            describe_packet(data)
        else:
            print(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, KeyError, TypeError, csv.Error, OSError, OverflowError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
