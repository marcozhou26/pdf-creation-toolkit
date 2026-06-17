---
name: pdf-creation-toolkit
description: End-to-end toolkit for creating polished, shareable PDF documents from content briefs, Markdown, layout profiles, HTML/CSS, and Python render scripts. Use when Codex needs to plan, write, design, initialize user-customizable PDF defaults, build, inspect, or QA visual PDFs such as learning guides, one-page reports, playbooks, knowledge maps, business explainers, printable handouts, or repeatable PDF templates, especially when HTML/CSS plus WeasyPrint is an appropriate production route.
---

# PDF Creation Toolkit

## Overview

Use this skill to turn source material into a polished PDF production package: content brief, user-customizable layout profile, visual specification, reusable HTML/CSS build files, generated PDF, preview images, and QA notes.

Keep generated work file-backed. Prefer a local project folder with `content.md`, `layout_profile.json`, `visual_spec.json`, `build_pdf.py`, `dist/output.html`, `dist/output.pdf`, and optional preview images over chat-only instructions.

## Initialization

When a user imports, installs, or starts using this skill for a recurring style, offer to initialize a reusable `layout_profile.json`.

```bash
python3 scripts/init_pdf_profile.py ./layout_profile.json
```

Use this profile for shared defaults such as colors, font stack, page size, margins, headers, footers, and section spacing. Then pass it into new projects:

```bash
python3 scripts/create_pdf_project.py ./my-pdf-project --profile ./layout_profile.json
```

The precedence is: built-in defaults, then `layout_profile.json`, then project-specific `visual_spec.json`. This lets a user keep a stable style while still overriding one PDF when needed.

## Core Workflow

1. Define the PDF contract.
   - Clarify audience, purpose, language, page size, page count, reading context, delivery channel, source material, privacy constraints, and must-have sections.
   - If the PDF will be shared publicly, run a public-content audit before packaging.

2. Choose the rendering route.
   - Use HTML/CSS plus WeasyPrint for visual, card-based, CJK-friendly, repeatable PDFs up to roughly 30 pages.
   - Use Pandoc/LaTeX or Typst for long text-heavy reports with academic structure.
   - Use ReportLab for data-heavy operational PDFs where exact programmatic placement matters more than design iteration.
   - Use presentation tools when the real artifact is a slide deck rather than a printable document.

3. Prepare content before styling.
   - Create or normalize a `content.md` file with section hierarchy, tables, callouts, captions, and page-level intent.
   - Do not start from visual decoration. First make the reader journey coherent.

4. Create the visual specification.
   - Use `layout_profile.json` for reusable defaults: page setup, colors, typography, header/footer, and layout rhythm.
   - Use `visual_spec.json` for one PDF's title, subtitle, language, and project-specific overrides.
   - Use the page patterns in `references/templates.md` when deciding page types.

5. Build a local project.
   - For a fresh project, run `scripts/create_pdf_project.py <target-folder>`.
   - Edit the generated `content.md` and `visual_spec.json`.
   - Render HTML first, inspect it, then render PDF.

6. QA the PDF.
   - Run `scripts/qa_pdf.py <pdf-path>` when a PDF exists.
   - Inspect page count, file size, metadata, preview images, missing glyphs, table overflow, orphan headings, cramped margins, and footer/header consistency.

7. Package only shareable runtime files.
   - Include `SKILL.md`, `agents/openai.yaml`, required `scripts/`, `references/`, and `assets/`.
   - Exclude one-off run outputs, personal notes, user-specific paths, temporary previews, logs, hidden system files, raw conversations, API keys, and brand-specific content unless the user explicitly asks to keep them.

## Resource Guide

- Read `references/workflow.md` for the detailed production sequence and route decision tree.
- Read `references/customization.md` when initializing or editing user-defined layout variables.
- Read `references/templates.md` when drafting a content template, visual spec, or page pattern.
- Read `references/prompt-patterns.md` when creating agent prompts for content design, build execution, or visual QA.
- Read `references/production-notes.md` for environment setup, fonts, WeasyPrint notes, and troubleshooting.
- Read `references/quality-checklist.md` before declaring a PDF package complete.
- Use `assets/starter-project/` as a neutral starting project that can render HTML without extra dependencies and render PDF when WeasyPrint is installed.

## Scripts

`scripts/create_pdf_project.py`

Creates a new local PDF project from the bundled starter files. Use it whenever the user asks to create a new PDF, template, or repeatable PDF workflow and no suitable project already exists. Pass `--profile <layout_profile.json>` to apply initialized user defaults.

`scripts/init_pdf_profile.py`

Creates a reusable `layout_profile.json` from the default profile or a preset. Use it after install/import or whenever a user wants to define colors, fonts, page chrome, or layout defaults for future projects.

`scripts/qa_pdf.py`

Runs structural checks and optional preview rendering for a generated PDF. It uses available local tools such as `qpdf`, `pdfinfo`, and `pdftoppm` when present, and degrades gracefully when they are missing.

`scripts/audit_public_package.py`

Scans a skill or PDF project folder for common public-sharing leaks such as platform names, local absolute paths, personal handles, and one-off run artifacts. Run this before zipping any public package.

## Starter Build Pattern

After creating a project:

```bash
python3 build_pdf.py --html-only
python3 build_pdf.py
```

The first command writes `dist/output.html` for layout inspection. The second command writes `dist/output.pdf` if WeasyPrint is installed.

If WeasyPrint is unavailable, keep the generated HTML and install the dependency before PDF rendering. Do not fake a completed PDF.

## Completion Standard

A completed PDF creation task should leave behind:

- the generated PDF or a clear reason PDF rendering is blocked,
- the source content file,
- the layout profile used for shared styling,
- the visual spec,
- the build script or template,
- any preview images used for inspection,
- a brief QA result or checklist note,
- and, for public sharing, a clean package audit result.
