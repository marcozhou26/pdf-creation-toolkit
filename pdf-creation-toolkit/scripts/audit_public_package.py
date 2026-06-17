#!/usr/bin/env python3
"""Scan a PDF project or skill folder for common public-sharing leaks."""

import argparse
import json
import re
import sys
from pathlib import Path


DEFAULT_PATTERNS = [
    "/" + "Users/",
    "Users" + r"\\",
    "/" + "home/user/workspace",
    "Down" + "loads/",
    r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    r"sk-[A-Za-z0-9]{20,}",
    r"AKIA[0-9A-Z]{16}",
    r"BEGIN (RSA |OPENSSH |)PRIVATE KEY",
    r"xox[baprs]-[A-Za-z0-9-]+",
]

TEXT_SUFFIXES = {
    ".md",
    ".txt",
    ".py",
    ".html",
    ".css",
    ".json",
    ".yaml",
    ".yml",
    ".toml",
    ".csv",
    ".svg",
}

SKIP_DIRS = {".git", "__pycache__", ".venv", "node_modules", ".DS_Store"}


def is_text_candidate(path):
    return path.suffix.lower() in TEXT_SUFFIXES


def scan_file(path, patterns):
    findings = []
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError as exc:
        return [{"line": None, "pattern": "read_error", "text": str(exc)}]

    for index, line in enumerate(text.splitlines(), start=1):
        for pattern in patterns:
            if re.search(pattern, line, flags=re.IGNORECASE):
                findings.append(
                    {"line": index, "pattern": pattern, "text": line.strip()[:240]}
                )
    return findings


def iter_files(root):
    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file():
            yield path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", help="Folder to scan")
    parser.add_argument(
        "--blocked-term",
        action="append",
        default=[],
        help="Additional regex term to flag; repeat for project-specific brands, names, or handles",
    )
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    if not root.exists():
        raise SystemExit("Path does not exist: {0}".format(root))

    patterns = DEFAULT_PATTERNS + args.blocked_term
    report = {"root": str(root), "findings": [], "skipped_binary_files": 0}

    for path in iter_files(root):
        if not is_text_candidate(path):
            report["skipped_binary_files"] += 1
            continue
        findings = scan_file(path, patterns)
        if findings:
            report["findings"].append(
                {"file": str(path.relative_to(root)), "matches": findings}
            )

    report["ok"] = not report["findings"]
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
