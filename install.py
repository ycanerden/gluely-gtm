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


def install(host, project, dry_run=False):
    base = Path(project).expanduser().resolve(strict=True)
    if not base.is_dir() or base in (Path.home().resolve(), Path(base.anchor)):
        raise ValueError("Choose an existing project directory, not your home or filesystem root.")
    dst = base / TARGET[host] / "skills"
    if dst.parent.is_symlink() or dst.is_symlink() or dst.resolve() != dst:
        raise ValueError(f"Refusing an indirect skills directory at {dst}")
    skills = sorted(s for s in SOURCE.iterdir() if (s / "SKILL.md").is_file())
    if not skills or any(p.is_symlink() for p in [SOURCE, *SOURCE.rglob("*")]):
        raise ValueError("Expected complete skill folders without symbolic links.")
    existing = [s.name for s in skills if os.path.lexists(dst / s.name)]
    if existing:
        raise ValueError(f"Already present in {dst}: {', '.join(existing)}. No skills replaced.")
    print(f"{len(skills)} skills -> {dst}")
    if not dry_run:
        dst.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=dst, prefix=".gluely-") as staging:
            for src in skills:
                shutil.copytree(src, Path(staging) / src.name,
                                ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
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
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        install(args.host, args.project, args.dry_run)
    except (ValueError, OSError) as exc:
        sys.exit(f"Install stopped: {exc}")
