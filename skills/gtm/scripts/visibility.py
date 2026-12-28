"""Offline search checks. The user supplies exports, HTML and captured answers."""
from collections import defaultdict
from html.parser import HTMLParser
import math
import re
from urllib.parse import urljoin, urldefrag

from core import clean, count, day, domain, filled, read, require, rows, url
from results import ratio

PAGES = ("Top pages", "Clicks", "Impressions", "Position")
ANSWERS = ("run_id", "date", "engine", "model", "locale", "mode", "question", "answer", "citations", "source")


def seo(path):
    data = rows(path, PAGES, strict=False)
    require(data, "Expected an English Search Console Pages export for one window.")
    seen, pages = set(), []
    for row in data:
        page = row["Top pages"]
        url(page)
        require(page not in seen, "Repeated URL. Use one Pages export for a single window.")
        seen.add(page)
        clicks, impr = [count(row[key], key) for key in ("Clicks", "Impressions")]
        position = float(row["Position"])
        require(math.isfinite(position) and position >= 1, f"Invalid average position for {page}.")
        require(impr and clicks <= impr, f"Check clicks and impressions for {page}.")
        pages.append({"url": page, "clicks": clicks, "impressions": impr, "position": position,
                      "ctr": ratio(clicks, impr)["percent"]})
    # Compare like positions in this file. This is a review queue, not a traffic estimate.
    for p in pages:
        if p["position"] <= 3:
            label = "1–3"
        elif p["position"] <= 10:
            label = ">3–10"
        elif p["position"] <= 20:
            label = ">10–20"
        else:
            label = ">20"
        p["band"] = label
    for p in pages:
        peers = [other for other in pages if other["band"] == p["band"] and other != p]
        clicks, impr = sum(a["clicks"] for a in peers), sum(a["impressions"] for a in peers)
        p["other_pages"] = len(peers)
        p["peer_ctr"] = ratio(clicks, impr)["percent"]
        if not peers:
            p["inspect"] = "Read top queries and intent. No other page in this position band."
        elif p["clicks"] * impr < p["impressions"] * clicks:
            p["inspect"] = "Check branded mix, device, intent and actual snippet before rewriting."
        else:
            p["inspect"] = "Check the page's next step and qualified conversions."
    ordered = sorted(pages, key=lambda p: (-p["impressions"], p["url"]))
    return {"pages": ordered, "clicks": sum(p["clicks"] for p in pages),
            "impressions": sum(p["impressions"] for p in pages),
            "basis": "Same export, weighted CTR of other pages in each average position band. Inspect in exposure order. No uplift estimate."}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.titles, self.headings, self.canonicals, self.directives = [], [], [], []
        self.current = None
        self.links = []

    def handle_starttag(self, tag, attrs):
        values = {k: v or "" for k, v in attrs}
        if tag in ("title", "h1"):
            self.current = self.titles if tag == "title" else self.headings
            self.current.append("")
        if tag == "link" and "canonical" in clean(values.get("rel", "")).split():
            self.canonicals.append(values.get("href", "").strip())
        if tag == "meta" and clean(values.get("name", "")) in ("robots", "googlebot"):
            self.directives.append(clean(values.get("content", "")))
        if tag == "a" and values.get("href"):
            self.links.append(values["href"])

    def handle_endtag(self, tag):
        if tag in ("title", "h1"):
            self.current = None

    def handle_data(self, data):
        if self.current is not None:
            self.current[-1] += data


def inspect_html(path, page_url):
    host = url(page_url)
    report = Page()
    report.feed(read(path))
    report.close()
    warnings, internal = [], set()
    for name, items in (("title", report.titles), ("h1", report.headings)):
        if not any(t.strip() for t in items):
            warnings.append(f"missing_{name}_in_snapshot")
        if len(items) > 1:
            warnings.append(f"review_multiple_{name}")
    if any(re.search(r"\b(?:noindex|none)\b", v) for v in report.directives):
        warnings.append("noindex_in_meta")
    if any(re.search(r"\bnosnippet\b|\bmax-snippet:\s*0\b", v) for v in report.directives):
        warnings.append("snippet_restricted_in_meta")
    canonical = [urljoin(page_url, v) if v else "" for v in report.canonicals]
    if len(canonical) != 1 or not canonical[0]:
        warnings.append("review_canonical_count")
    elif canonical[0] != page_url:
        warnings.append("canonical_points_elsewhere")
    for link in report.links:
        try:
            target = urldefrag(urljoin(page_url, link))[0]
            if target != page_url and url(target) == host:
                internal.add(target)
        except ValueError:
            pass
    return {"page": page_url, "title": [t.strip() for t in report.titles],
            "h1": [t.strip() for t in report.headings], "canonical": canonical,
            "meta_robots": report.directives, "other_internal_links": sorted(internal),
            "inspect": warnings, "limits": "Saved HTML only. No live status, headers, robots.txt, rendered DOM or index check."}


def geo(path, brand, host, as_of):
    require(filled(brand), "Supply the literal brand to measure.")
    host = domain(host)
    pattern = re.compile(r"(?<!\w)" + re.escape(brand.strip()) + r"(?!\w)", re.I)
    data = rows(path, ANSWERS)
    require(data, "Supply captured answers. Missing runs cannot be counted as misses.")
    seen, sources, groups = set(), set(), defaultdict(list)
    dims = ("engine", "model", "locale", "mode", "question")
    for row in data:
        run = row["run_id"]
        require(filled(run) and run not in seen, f"Missing or duplicate run ID {run!r}.")
        require(all(filled(row[key]) for key in (*dims, "answer", "source")), f"{run} needs a full answer and provenance.")
        require(row["source"] not in sources, f"{run} reuses a capture reference. Give each run its own reference.")
        require(day(row["date"]) <= as_of, f"{run} is dated in the future.")
        seen.add(run)
        sources.add(row["source"])
        field = row["citations"]
        require(field, f"{run} needs citation URLs, none, or unknown.")
        observed = clean(field) != "unknown"
        links = [] if clean(field) in ("none", "unknown") else [s.strip() for s in field.split("|")]
        own = []
        for link in links:
            site = url(link)
            if site == host or site.endswith("." + host):
                own.append(link)
        prose = re.sub(r"https?://\S+", " ", row["answer"], flags=re.I)
        groups[tuple(row[k] for k in dims)].append(
            {"id": run, "date": row["date"], "source": row["source"], "mentioned": bool(pattern.search(prose)),
             "cited": bool(own) if observed else None, "own_urls": sorted(set(own)), "all_urls": links})
    results = []
    for key in sorted(groups):
        runs = groups[key]
        observed = [r for r in runs if r["cited"] is not None]
        results.append({**dict(zip(dims, key)), "samples": len(runs),
                        "mentions": ratio(sum(r["mentioned"] for r in runs), len(runs)),
                        "citations": ratio(sum(r["cited"] for r in observed), len(observed)),
                        "unknown_citations": len(runs) - len(observed), "runs": runs})
    return {"brand": brand, "domain": host, "groups": results,
            "limits": "Literal mentions in supplied prose and linked domains are separate. No ranking or recommendation inferred."}
