#!/usr/bin/env python3
"""Create or customize a layout_profile.json for PDF projects."""

import argparse
import json
import sys
from pathlib import Path


PRESETS = {
    "clean": {
        "colors": {
            "accent": "#2563EB",
            "secondary": "#F97316",
            "background": "#F8FAFC",
            "surface": "#FFFFFF",
        }
    },
    "warm": {
        "colors": {
            "accent": "#B45309",
            "secondary": "#0F766E",
            "background": "#FFFBF2",
            "surface": "#FFFFFF",
            "border": "#E7D7BF",
        }
    },
    "mono": {
        "colors": {
            "accent": "#111827",
            "secondary": "#6B7280",
            "background": "#F9FAFB",
            "surface": "#FFFFFF",
            "border": "#D1D5DB",
        }
    },
    "editorial": {
        "colors": {
            "accent": "#7C2D12",
            "secondary": "#1D4ED8",
            "background": "#F8FAFC",
            "surface": "#FFFFFF",
            "border": "#CBD5E1",
        },
        "typography": {
            "body_font_size": "10.8pt",
            "line_height": 1.62,
            "h1_font_size": "28pt",
            "h2_font_size": "15.5pt",
        },
        "layout": {
            "section_padding": "5mm",
            "section_gap": "6mm",
            "section_radius": "3px",
        },
    },
}


def merge_dict(base, override):
    merged = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = merge_dict(merged[key], value)
        else:
            merged[key] = value
    return merged


def set_if(value, data, section, key):
    if value is not None:
        data.setdefault(section, {})[key] = value


def load_default_profile():
    skill_root = Path(__file__).resolve().parents[1]
    path = skill_root / "assets" / "default-layout-profile.json"
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", help="Where to write layout_profile.json")
    parser.add_argument(
        "--preset",
        choices=sorted(PRESETS),
        default="clean",
        help="Starting visual preset",
    )
    parser.add_argument("--profile-name", help="Profile name")
    parser.add_argument("--accent-color", help="Primary accent hex color")
    parser.add_argument("--secondary-color", help="Secondary accent hex color")
    parser.add_argument("--background-color", help="Page background hex color")
    parser.add_argument("--surface-color", help="Card/table surface hex color")
    parser.add_argument("--text-color", help="Main text hex color")
    parser.add_argument("--muted-color", help="Muted text hex color")
    parser.add_argument("--border-color", help="Border hex color")
    parser.add_argument("--font-stack", help="CSS font-family stack")
    parser.add_argument("--body-font-size", help="Body font size, such as 10.5pt")
    parser.add_argument("--line-height", type=float, help="Body line height")
    parser.add_argument("--h1-font-size", help="Cover title font size")
    parser.add_argument("--h2-font-size", help="Section title font size")
    parser.add_argument("--page-size", help="Page size, such as A4 or Letter")
    parser.add_argument(
        "--orientation",
        choices=["portrait", "landscape"],
        help="Page orientation",
    )
    parser.add_argument("--page-margin", help="CSS page margin, such as '16mm 15mm'")
    parser.add_argument("--header-left", help="Header left text")
    parser.add_argument("--header-right", help="Header right text")
    parser.add_argument("--footer-left", help="Footer left text")
    parser.add_argument(
        "--footer-right",
        help="Footer right text. Use 'page' for page number.",
    )
    parser.add_argument("--section-radius", help="Card/section radius, such as 6px")
    parser.add_argument("--section-padding", help="Section padding, such as 6mm")
    parser.add_argument("--force", action="store_true", help="Overwrite output")
    args = parser.parse_args()

    output = Path(args.output).expanduser().resolve()
    if output.exists() and not args.force:
        raise SystemExit("Output exists. Pass --force to overwrite: {0}".format(output))

    profile = merge_dict(load_default_profile(), PRESETS[args.preset])
    if args.profile_name:
        profile["profile_name"] = args.profile_name

    set_if(args.accent_color, profile, "colors", "accent")
    set_if(args.secondary_color, profile, "colors", "secondary")
    set_if(args.background_color, profile, "colors", "background")
    set_if(args.surface_color, profile, "colors", "surface")
    set_if(args.text_color, profile, "colors", "text")
    set_if(args.muted_color, profile, "colors", "muted")
    set_if(args.border_color, profile, "colors", "border")
    set_if(args.font_stack, profile, "typography", "font_stack")
    set_if(args.body_font_size, profile, "typography", "body_font_size")
    set_if(args.line_height, profile, "typography", "line_height")
    set_if(args.h1_font_size, profile, "typography", "h1_font_size")
    set_if(args.h2_font_size, profile, "typography", "h2_font_size")
    set_if(args.page_size, profile, "page", "page_size")
    set_if(args.orientation, profile, "page", "orientation")
    set_if(args.page_margin, profile, "page", "page_margin")
    set_if(args.header_left, profile, "chrome", "header_left")
    set_if(args.header_right, profile, "chrome", "header_right")
    set_if(args.footer_left, profile, "chrome", "footer_left")
    set_if(args.footer_right, profile, "chrome", "footer_right")
    set_if(args.section_radius, profile, "layout", "section_radius")
    set_if(args.section_padding, profile, "layout", "section_padding")

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(profile, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    print(
        json.dumps(
            {
                "profile": str(output),
                "preset": args.preset,
                "next_step": "Pass this file to create_pdf_project.py with --profile.",
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
