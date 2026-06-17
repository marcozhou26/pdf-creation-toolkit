# PDF Creation Toolkit

PDF Creation Toolkit is a reusable Codex Skill for turning structured content into readable, customizable, batch-friendly PDF materials.

It is especially useful for courseware, explanatory handouts, knowledge maps, playbooks, operating guides, and other PDF documents where the reader needs clarity more than decorative layout.

## Why Use It

### 1. Built For Courseware And Explanatory Materials

Many PDF tasks are not formal reports or slide decks. They are teaching materials, short explainers, method cards, internal playbooks, training handouts, or visual guides.

This Skill is designed for that middle ground: documents that need clear structure, visual hierarchy, tables, cards, callouts, and reliable page output.

### 2. Customizable Layout With Strong Readability

The toolkit separates shared layout preferences from one-off project details:

- `layout_profile.json`: reusable defaults for colors, fonts, page setup, margins, headers, footers, and spacing.
- `visual_spec.json`: project-specific title, subtitle, language, and local overrides.

This makes the output easier to adapt without rewriting the whole rendering script. A user can keep a consistent style while changing palette, typography, page chrome, or spacing for a specific audience.

### 3. Good For Batch PDF Creation

The Skill includes scripts and starter assets for repeatable PDF production:

- initialize a reusable layout profile,
- create new PDF projects from the same starter,
- render HTML first for quick inspection,
- render PDF when WeasyPrint is installed,
- run structural QA on generated PDFs,
- audit public packages before sharing.

This makes it suitable for recurring workflows such as course modules, weekly handouts, client explainers, internal enablement packs, or template-based PDF batches.

## What Is Inside

```text
pdf-creation-toolkit/
  SKILL.md
  agents/openai.yaml
  scripts/
    init_pdf_profile.py
    create_pdf_project.py
    qa_pdf.py
    audit_public_package.py
  references/
    customization.md
    workflow.md
    templates.md
    prompt-patterns.md
    production-notes.md
    quality-checklist.md
  assets/
    default-layout-profile.json
    starter-project/
```

## Quick Start

Install the Skill folder into your Codex Skills directory, or use it from a local path.

Create a reusable layout profile:

```bash
python3 pdf-creation-toolkit/scripts/init_pdf_profile.py ./layout_profile.json --preset clean
```

Create a new PDF project using that profile:

```bash
python3 pdf-creation-toolkit/scripts/create_pdf_project.py ./my-pdf-project --profile ./layout_profile.json
```

Render HTML first:

```bash
cd ./my-pdf-project
python3 build_pdf.py --html-only
```

Render PDF after installing requirements:

```bash
python3 -m pip install -r requirements.txt
python3 build_pdf.py
```

## Customization Model

The toolkit uses a simple override chain:

```text
built-in defaults -> layout_profile.json -> visual_spec.json
```

Use `layout_profile.json` for reusable style decisions:

- colors and palette,
- font stack and type scale,
- page size and margins,
- header and footer text,
- section spacing,
- table and callout rhythm.

Use `visual_spec.json` for one PDF's local choices:

- title,
- subtitle,
- language,
- project-specific overrides.

## Requirements

- Python 3.9+
- WeasyPrint for PDF rendering
- Optional: `qpdf`, `pdfinfo`, and `pdftoppm` for deeper PDF QA

The starter can render HTML without WeasyPrint. PDF rendering requires WeasyPrint and its platform dependencies.

## Public Package Safety

Before sharing a generated package, run:

```bash
python3 pdf-creation-toolkit/scripts/audit_public_package.py ./path-to-package
```

The public package should not contain private notes, local absolute paths, raw conversations, credentials, or one-off personal usage records.

## Status

Public-ready Skill package. PDF rendering depends on the target machine's WeasyPrint installation.

## License

No license has been selected yet.
