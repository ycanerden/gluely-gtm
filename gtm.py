#!/usr/bin/env python3
"""Run the same code shipped with the gtm skill, without installation."""
from pathlib import Path
import runpy
import sys

if __name__ == "__main__":
    sys.dont_write_bytecode = True
    scripts = Path(__file__).resolve().parent / "skills" / "gtm" / "scripts"
    sys.path.insert(0, str(scripts))
    runpy.run_path(str(scripts / "gtm.py"), run_name="__main__")
