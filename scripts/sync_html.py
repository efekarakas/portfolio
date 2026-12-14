#!/usr/bin/env python3
"""Generate the Pages entry point from the single editable V5 source."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def sync(root=ROOT, check=False):
    source = root / "Efe-Karakas-Portfolio-V5.html"
    target = root / "index.html"
    content = source.read_bytes()
    if check:
        if not target.exists() or target.read_bytes() != content:
            print("HTML files differ. Run: python3 scripts/sync_html.py")
            return 1
    else:
        target.write_bytes(content)
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on drift without writing files")
    raise SystemExit(sync(check=parser.parse_args().check))
