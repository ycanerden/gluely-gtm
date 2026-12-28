"""Small, strict file formats for a private, single-writer GTM workspace."""
import csv
import datetime as dt
import hashlib
import io
import json
import os
from pathlib import Path
import re
import tempfile
from urllib.parse import urlsplit
from uuid import uuid4

AUDIENCE = "id domain segment role state opt_out route via route_ok email_status share_ok signal source observed_on last_touch".split()
BLOCKS = "kind value source".split()
OUTCOMES = "id contacted_on tracked_through reply_on positive_on held_on spent_cents".split()
DECISIONS = ("review", "draft", "revise", "enrich", "hold", "skip")
VERSION = "0.1.0"


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def clean(value):
    return " ".join(str(value).casefold().split())


def filled(value):
    return isinstance(value, str) and clean(value) not in {
        "", "-", "n/a", "na", "none", "null", "unknown", "tbd", "todo", "?", "pending", "unsure"}


def slug(value):
    require(isinstance(value, str) and re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,62}", value),
            f"Use a short lowercase ID with letters, digits, hyphens or underscores. Got {value!r}.")
    return value


def day(value):
    try:
        if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            raise ValueError
        return dt.date.fromisoformat(value)
    except ValueError:
        raise ValueError(f"Expected a calendar date YYYY-MM-DD. Got {value!r}.") from None


def number(value, field, minimum=0):
    require(type(value) is int and value >= minimum, f"{field} must be an integer >= {minimum}.")
    return value


def count(value, field):
    require(isinstance(value, str) and re.fullmatch(r"[0-9]+", value),
            f"{field} must be a nonnegative integer.")
    return int(value)


def domain(raw):
    """Match exact normalized hosts. Do not silently collapse unrelated tenants."""
    require(isinstance(raw, str), "Missing domain")
    d = raw.strip().lower().rstrip(".").removeprefix("www.")
    require(len(d) <= 253 and "." in d and all(
        re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label)
        for label in d.split(".")), f"Invalid domain {raw!r}. Use a host such as willow.example.")
    return d


def url(value):
    parts = urlsplit(value)
    require(parts.scheme in ("https", "http") and parts.hostname and not parts.username
            and not parts.password and not re.search(r"\s", value),
            f"Expected an absolute http(s) URL without credentials. Got {value!r}.")
    _ = parts.port
    return domain(parts.hostname)


def stable(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def fingerprint(obj):
    return hashlib.sha256(stable(obj).encode()).hexdigest()[:16]


def reject_duplicates(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, f"Duplicate JSON key {key!r}.")
        obj[key] = value
    return obj


def read(path):
    require(not path.is_symlink() and path.is_file(), f"Missing or indirect file {path}.")
    return path.read_text(encoding="utf-8-sig")


def load(path, kind=dict):
    try:
        obj = json.loads(read(path), object_pairs_hook=reject_duplicates)
    except ValueError as exc:
        raise ValueError(f"{path.name}: {exc}") from exc
    require(isinstance(obj, kind), f"{path.name} must contain a JSON {kind.__name__}.")
    return obj


def save(path, obj, replace=False):
    data = json.dumps(obj, ensure_ascii=False, allow_nan=False, indent=2) + "\n"
    if not replace:
        with path.open("x", encoding="utf-8") as f:
            f.write(data)
        return
    require(path.is_file() and not path.is_symlink(), f"Refusing to replace {path}.")
    with tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", delete=False) as f:
        f.write(data)
    os.replace(f.name, path)


def table(path, fields, records=()):
    with path.open("x", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def rows(path, fields, strict=True):
    reader = csv.reader(io.StringIO(read(path), newline=""), strict=True)
    names = [name.strip() for name in next(reader, [])]
    require(names and len(set(names)) == len(names) and all(names), f"{path.name} has missing or repeated headers.")
    missing, extra = set(fields) - set(names), set(names) - set(fields)
    require(not missing, f"{path.name} missing columns: {', '.join(sorted(missing))}.")
    require(not strict or not extra, f"{path.name} unexpected columns: {', '.join(sorted(extra))}.")
    out = []
    for line in reader:
        if not line:
            continue
        require(len(line) == len(names), f"{path.name} row {reader.line_num} has the wrong column count.")
        out.append(dict(zip(names, (v.strip() for v in line))))
    return out


def root_path(path):
    base = Path(path).expanduser().absolute()
    require(not base.is_symlink(), "Use a direct workspace path.")
    return base.resolve()


def workspace(path):
    base = root_path(path)
    config = load(base / "company.json")
    require(config.get("schema") == 1 and filled(config.get("workspace_id")) and filled(config.get("company")),
            "Missing workspace identity. Use init in a new directory.")
    require((base / "campaigns").is_dir() and not (base / "campaigns").is_symlink(), "Invalid campaigns directory.")
    return base, config


def init(path, company):
    require(filled(company), "Give the project a company name.")
    base = root_path(path)
    require(not base.exists(), f"{base} exists. Choose a new workspace or use status.")
    base.mkdir(mode=0o700, parents=True)
    (base / ".gitignore").write_text("*\n", encoding="utf-8")
    (base / "campaigns").mkdir()
    save(base / "company.json", {"schema": 1, "workspace_id": uuid4().hex, "company": company,
                                "offer": "", "voice": "", "proof": {}})
    save(base / "lessons.json", [])
    table(base / "blocks.csv", BLOCKS)
    return base


def folder(base, name):
    campaign = base / "campaigns" / slug(name)
    require(not campaign.is_symlink() and campaign.is_dir(), f"Unknown or indirect campaign {name!r}.")
    return campaign


def default_brief(name):
    return {"play": name, "hypothesis": "", "segments": [], "roles": [], "ask": "",
            "routes": ["intro", "direct", "email"],
            "primary": "held", "window_days": 14, "review_after": 10,
            "signal_days": 30, "cooldown_days": 14, "pilot_limit": 10,
            "currency": "USD", "budget_cents": 0, "providers": []}


def play_library(key=None):
    root = Path(__file__).resolve().parent.parent / "assets" / "plays"
    if key is None:
        return [play_library(file.stem) for file in sorted(root.glob("*.json"))]
    obj = load(root / (slug(key) + ".json"))
    require(obj.get("id") == key and filled(obj.get("name")) and isinstance(obj.get("brief"), dict),
            "Invalid play. Its ID must match its filename.")
    require(set(obj["brief"]) <= {"hypothesis", "ask", "routes", "primary", "window_days", "review_after",
                                 "signal_days", "cooldown_days", "pilot_limit"},
            "Play starters cannot change identity, provider settings, budget or target definitions.")
    return obj


def new_campaign(base, name, prior=None, audience=(), drafts=None, outcomes=(), brief=None, template=None):
    path = base / "campaigns" / slug(name)
    require(not path.exists() and not path.is_symlink(), f"Campaign {name!r} exists. Choose another ID.")
    if prior:
        brief = load(folder(base, prior) / "brief.json")
    if template:
        require(not prior and not brief, "Choose either a starter or a previous brief.")
        brief = dict(default_brief(template), **play_library(template)["brief"])
    path.mkdir()
    save(path / "brief.json", brief or default_brief(name))
    table(path / "audience.csv", AUDIENCE, audience)
    table(path / "outcomes.csv", OUTCOMES, outcomes)
    save(path / "drafts.json", drafts or {})
    return path


def validate_brief(config, brief, as_of):
    require(filled(config.get("offer")), "Add an offer to company.json.")
    proofs = config.get("proof")
    require(isinstance(proofs, dict), "company.json needs a proof object.")
    for key, proof in proofs.items():
        slug(key)
        require(isinstance(proof, dict) and filled(proof.get("text")) and filled(proof.get("source"))
                and day(proof.get("on")) <= as_of, f"Proof {key} needs a statement, source and valid date.")
    require(set(brief) == set(default_brief("x")), "brief.json fields differ from the template. Check the file guide.")
    slug(brief["play"])
    for key in ("hypothesis", "ask"):
        require(filled(brief[key]), f"Add {key} to brief.json.")
    for key in ("segments", "roles"):
        v = brief[key]
        require(isinstance(v, list) and v and all(filled(x) for x in v), f"Supply a nonempty {key} list.")
    routes = brief["routes"]
    require(isinstance(routes, list) and routes and all(x in ("intro", "direct", "email") for x in routes),
            "Specify at least one route from intro, direct and email.")
    require(brief["primary"] in ("held", "positive", "reply"), "primary must be held, positive or reply.")
    for key in ("window_days", "review_after", "signal_days", "pilot_limit"):
        number(brief[key], key, 1)
    number(brief["cooldown_days"], "cooldown_days")
    require(isinstance(brief["currency"], str) and re.fullmatch("[A-Z]{3}", brief["currency"]),
            "Use a three-letter currency code.")
    number(brief["budget_cents"], "budget_cents")
    require(isinstance(brief["providers"], list), "providers must be an ordered list.")
    names = set()
    for vendor in brief["providers"]:
        require(isinstance(vendor, dict) and filled(vendor.get("name")) and "max_cents" in vendor,
                "Each provider needs name and max_cents. Use null for an unknown price.")
        key = clean(vendor["name"])
        require(key not in names, "Duplicate provider.")
        names.add(key)
        if vendor["max_cents"] is not None:
            number(vendor["max_cents"], "max_cents")
