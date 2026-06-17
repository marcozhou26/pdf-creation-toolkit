#!/usr/bin/env python3
"""Create a neutral PDF project from the bundled starter files."""

import argparse
import json
import shutil
import sys
from pathlib import Path


def merge_dict(base, override):
    merged = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = merge_dict(merged[key], value)
        else:
            merged[key] = value
    return merged


def copy_starter(starter_dir, target_dir, force):
    if target_dir.exists() and any(target_dir.iterdir()) and not force:
        raise SystemExit(
            "Target folder exists and is not empty. Choose a new folder or pass --force."
        )
    target_dir.mkdir(parents=True, exist_ok=True)
    for item in starter_dir.iterdir():
        destination = target_dir / item.name
        if item.is_dir():
            shutil.copytree(str(item), str(destination), dirs_exist_ok=force)
        else:
            if destination.exists() and not force:
                raise SystemExit("File exists: {0}".format(destination))
            shutil.copy2(str(item), str(destination))


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, data):
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def update_profile(target_dir, default_profile_path, profile_path):
    project_profile_path = target_dir / "layout_profile.json"
    profile = load_json(default_profile_path)
    if project_profile_path.exists():
        profile = merge_dict(profile, load_json(project_profile_path))
    if profile_path:
        profile = merge_dict(profile, load_json(profile_path))
    write_json(project_profile_path, profile)


def update_spec(target_dir, title, subtitle):
    spec_path = target_dir / "visual_spec.json"
    data = load_json(spec_path)
    if title:
        data["title"] = title
    if subtitle:
        data["subtitle"] = subtitle
    write_json(spec_path, data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", help="Folder for the new PDF project")
    parser.add_argument("--title", help="Optional document title")
    parser.add_argument("--subtitle", help="Optional document subtitle")
    parser.add_argument(
        "--profile",
        help="Optional layout_profile.json to merge into the project defaults",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Allow overwriting files in an existing project folder",
    )
    args = parser.parse_args()

    skill_root = Path(__file__).resolve().parents[1]
    starter_dir = skill_root / "assets" / "starter-project"
    default_profile_path = skill_root / "assets" / "default-layout-profile.json"
    target_dir = Path(args.target).expanduser().resolve()
    profile_path = Path(args.profile).expanduser().resolve() if args.profile else None

    if not starter_dir.exists():
        raise SystemExit("Starter project not found: {0}".format(starter_dir))
    if not default_profile_path.exists():
        raise SystemExit("Default layout profile not found: {0}".format(default_profile_path))
    if profile_path and not profile_path.exists():
        raise SystemExit("Profile not found: {0}".format(profile_path))

    copy_starter(starter_dir, target_dir, args.force)
    update_profile(target_dir, default_profile_path, profile_path)
    update_spec(target_dir, args.title, args.subtitle)

    result = {
        "project_path": str(target_dir),
        "content": str(target_dir / "content.md"),
        "layout_profile": str(target_dir / "layout_profile.json"),
        "visual_spec": str(target_dir / "visual_spec.json"),
        "build_script": str(target_dir / "build_pdf.py"),
        "next_steps": [
            "Edit content.md, layout_profile.json, and visual_spec.json",
            "Run: python3 build_pdf.py --html-only",
            "Run: python3 build_pdf.py",
        ],
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    sys.exit(main())
