#!/usr/bin/env python3
"""Project-only installer for hosts that read Agent Skills directories."""
import argparse
import os
from pathlib import Path
import shutil
import sys
import tempfile

TARGET = {"codex": ".agents", "cursor": ".cursor", "claude": ".claude", "grok": ".grok"}
SOURCE = Path(__file__).resolve().parent / "skills"
REQUIRED = {
    "gtm", "gtm-setup", "gtm-plan", "gtm-audience", "gtm-enrich", "gtm-outbound",
    "gtm-ship", "gtm-review", "gtm-diagnose", "gtm-learn", "gtm-seo", "gtm-geo",
    "gtm-capture",
}
IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store")


def file_map(root):
    """Compare only regular files in the distribution. Never follow project links."""
    if root.is_symlink() or not root.is_dir():
        raise ValueError(f"Expected a direct skill directory at {root}")
    files = {}
    for folder, dirs, names in os.walk(root, onerror=walk_error, followlinks=False):
        here = Path(folder)
        ignored = IGNORE(folder, dirs + names)
        dirs[:] = [name for name in dirs if name not in ignored]
        for name in dirs + names:
            item = here / name
            if name in ignored:
                continue
            if item.is_symlink():
                raise ValueError(f"Refusing a symbolic link at {item}")
            if name in names:
                if not item.is_file():
                    raise ValueError(f"Expected a regular file at {item}")
                files[item.relative_to(root)] = item
    return files


def walk_error(exc):
    raise exc


def same_skill(src, installed):
    source = file_map(src)
    copy = file_map(installed)
    return source.keys() == copy.keys() and all(
        original.stat().st_size == copy[key].stat().st_size
        and original.read_bytes() == copy[key].read_bytes()
        for key, original in source.items()
    )


def install(host, project, dry_run=False, check=False):
    base = Path(project).expanduser().resolve(strict=True)
    if not base.is_dir() or base in (Path.home().resolve(), Path(base.anchor)):
        raise ValueError("Choose an existing project directory, not your home or filesystem root.")
    dst = base / TARGET[host] / "skills"
    if dst.parent.is_symlink() or dst.is_symlink() or dst.resolve() != dst:
        raise ValueError(f"Refusing an indirect skills directory at {dst}")
    skills = sorted(s for s in SOURCE.iterdir() if (s / "SKILL.md").is_file())
    if {s.name for s in skills} != REQUIRED or SOURCE.is_symlink():
        raise ValueError("Incomplete Gluely distribution. Get a fresh copy of the full toolkit.")
    if not (SOURCE / "gtm/scripts/gtm.py").is_file():
        raise ValueError("The campaign runner is missing from this copy.")
    for src in skills:
        file_map(src)
    existing = [s for s in skills if os.path.lexists(dst / s.name)]
    if check or existing:
        if len(existing) != len(skills):
            missing = sorted(REQUIRED - {s.name for s in existing})
            raise ValueError(f"Incomplete installation at {dst}. Missing {', '.join(missing)}. Nothing changed.")
        changed = [s.name for s in skills if not same_skill(s, dst / s.name)]
        if changed:
            raise ValueError(f"Different files at {dst} in {', '.join(changed)}. Nothing changed.")
        print(f"Verified {len(skills)} skills in {dst}. Already installed. Nothing changed.")
        return
    print(f"{len(skills)} skills -> {dst}")
    if not dry_run:
        dst.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=dst, prefix=".gluely-") as staging:
            for src in skills:
                shutil.copytree(src, Path(staging) / src.name,
                                ignore=IGNORE)
            for src in skills:
                if not same_skill(src, Path(staging) / src.name):
                    raise ValueError(f"Could not verify the staged copy of {src.name}.")
            for src in skills:
                if os.path.lexists(dst / src.name):
                    raise ValueError(f"{src.name} appeared during install. Stopped.")
                (Path(staging) / src.name).rename(dst / src.name)
    print(" ".join(s.name for s in skills))
    if not dry_run:
        trigger = "$gtm" if host == "codex" else "/gtm"
        print(f"Open a fresh session in {base} and try: {trigger} walk me through the fictional demo")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", choices=list(TARGET))
    parser.add_argument("project", help="Existing project directory")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="Preview the destination without writing")
    mode.add_argument("--check", action="store_true", help="Verify existing project copies without writing")
    args = parser.parse_args()
    try:
        install(args.host, args.project, args.dry_run, args.check)
    except (ValueError, OSError) as exc:
        sys.exit(f"Install stopped: {exc}")
