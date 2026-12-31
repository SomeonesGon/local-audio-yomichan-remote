#!/usr/bin/env python3
"""Bump the add-on version and modification counter.

Usage:
    python scripts/bump_version.py 1.7.1
    python scripts/bump_version.py --patch   # 1.7.0 -> 1.7.1
    python scripts/bump_version.py --minor   # 1.7.0 -> 1.8.0
    python scripts/bump_version.py --major   # 1.7.0 -> 2.0.0
"""

import argparse
import json
import re
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION_FILE = ROOT / "plugin" / "version.txt"
MANIFEST_FILE = ROOT / "plugin" / "manifest.json"


def read_version():
    return VERSION_FILE.read_text().strip()


def bump(version, part):
    major, minor, patch = (int(x) for x in version.split(".")[:3])
    if part == "major":
        major += 1
        minor = 0
        patch = 0
    elif part == "minor":
        minor += 1
        patch = 0
    elif part == "patch":
        patch += 1
    return f"{major}.{minor}.{patch}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("version", nargs="?")
    parser.add_argument("--patch", action="store_true")
    parser.add_argument("--minor", action="store_true")
    parser.add_argument("--major", action="store_true")
    args = parser.parse_args()

    current = read_version()

    if args.version:
        new_version = args.version.lstrip("v")
    elif args.major:
        new_version = bump(current, "major")
    elif args.minor:
        new_version = bump(current, "minor")
    elif args.patch:
        new_version = bump(current, "patch")
    else:
        parser.error("provide a version or one of --patch/--minor/--major")

    if not re.fullmatch(r"\d+\.\d+\.\d+", new_version):
        raise SystemExit(f"invalid version: {new_version}")

    VERSION_FILE.write_text(new_version + "\n")

    manifest = json.loads(MANIFEST_FILE.read_text())
    manifest["human_version"] = new_version
    manifest["mod"] = int(time.time())
    MANIFEST_FILE.write_text(json.dumps(manifest, indent=2) + "\n")

    print(f"{current} -> {new_version}")


if __name__ == "__main__":
    main()