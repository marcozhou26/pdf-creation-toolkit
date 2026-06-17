#!/usr/bin/env python3
"""Run lightweight structural QA for a generated PDF."""

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def run_command(command):
    try:
        completed = subprocess.run(
            command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
        )
    except OSError as exc:
        return {"ok": False, "error": str(exc), "stdout": "", "stderr": ""}
    return {
        "ok": completed.returncode == 0,
        "returncode": completed.returncode,
        "stdout": completed.stdout.strip(),
        "stderr": completed.stderr.strip(),
    }


def parse_pdfinfo(text):
    info = {}
    for line in text.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            info[key.strip().lower().replace(" ", "_")] = value.strip()
    return info


def render_preview(pdf_path, preview_dir, max_pages):
    if not shutil.which("pdftoppm"):
        return {"skipped": True, "reason": "pdftoppm not found"}
    preview_dir.mkdir(parents=True, exist_ok=True)
    prefix = preview_dir / "page"
    command = [
        "pdftoppm",
        "-png",
        "-f",
        "1",
        "-l",
        str(max_pages),
        str(pdf_path),
        str(prefix),
    ]
    result = run_command(command)
    result["preview_dir"] = str(preview_dir)
    if result.get("ok"):
        result["files"] = [str(path) for path in sorted(preview_dir.glob("page-*.png"))]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", help="PDF file to inspect")
    parser.add_argument("--preview-dir", help="Optional folder for preview PNGs")
    parser.add_argument("--max-pages", type=int, default=3)
    parser.add_argument("--require-pages", type=int, help="Expected page count")
    args = parser.parse_args()

    pdf_path = Path(args.pdf).expanduser().resolve()
    report = {
        "pdf": str(pdf_path),
        "exists": pdf_path.exists(),
        "checks": {},
        "warnings": [],
        "errors": [],
    }

    if not pdf_path.exists():
        report["errors"].append("PDF does not exist.")
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 1

    report["size_bytes"] = pdf_path.stat().st_size
    with pdf_path.open("rb") as handle:
        report["checks"]["pdf_header"] = handle.read(5) == b"%PDF-"
    if not report["checks"]["pdf_header"]:
        report["errors"].append("File does not start with %PDF-.")

    if shutil.which("qpdf"):
        report["checks"]["qpdf"] = run_command(["qpdf", "--check", str(pdf_path)])
        if not report["checks"]["qpdf"].get("ok"):
            report["errors"].append("qpdf validation failed.")
    else:
        report["warnings"].append("qpdf not found; structural validation skipped.")

    if shutil.which("pdfinfo"):
        pdfinfo_result = run_command(["pdfinfo", str(pdf_path)])
        report["checks"]["pdfinfo"] = pdfinfo_result
        if pdfinfo_result.get("ok"):
            parsed = parse_pdfinfo(pdfinfo_result.get("stdout", ""))
            report["metadata"] = parsed
            if args.require_pages is not None:
                pages = int(parsed.get("pages", "-1"))
                if pages != args.require_pages:
                    report["errors"].append(
                        "Expected {0} pages, found {1}.".format(args.require_pages, pages)
                    )
        else:
            report["warnings"].append("pdfinfo failed.")
    else:
        report["warnings"].append("pdfinfo not found; metadata check skipped.")

    if args.preview_dir:
        report["checks"]["preview"] = render_preview(
            pdf_path, Path(args.preview_dir).expanduser().resolve(), args.max_pages
        )

    report["ok"] = not report["errors"]
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
