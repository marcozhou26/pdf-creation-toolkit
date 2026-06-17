# PDF Production Workflow

Use this reference when a task needs more than a quick one-off export.

## 1. Define The Contract

Capture these fields before building:

| Field | Decision |
| --- | --- |
| Audience | Who will read it and in what mood or context? |
| Purpose | Teach, persuade, summarize, decide, onboard, sell, or archive? |
| Format | A4, Letter, 16:9, square, booklet, or custom? |
| Length | Target pages and acceptable range. |
| Language | Single language, bilingual, CJK-heavy, or mixed? |
| Density | Executive scan, classroom explanation, reference manual, or data appendix? |
| Source | Markdown, notes, CSV, slides, docx, transcript, or structured data. |
| Distribution | Public web, private client file, print, email, chat attachment, or internal archive. |
| Constraints | Brand rules, fonts, file-size limits, privacy limits, accessibility needs. |

If the user provides raw notes, first turn them into a content outline. If the user provides finished content, preserve intent and focus on structure, typography, and rendering.

If the user will reuse this toolkit, initialize or locate a `layout_profile.json` before building the first project. Keep repeatable choices there: palette, font stack, page setup, page chrome, and layout rhythm.

## 2. Choose The Route

| PDF type | Preferred route | Why |
| --- | --- | --- |
| Visual guide, knowledge map, worksheet, colored report | HTML/CSS + WeasyPrint | CSS gives fast layout iteration, good cards/tables, and CJK font control. |
| Long report, whitepaper, technical paper | Typst or Pandoc/LaTeX | Better document structure, references, footnotes, and long-form flow. |
| Invoice, certificate, operational table report | ReportLab | Deterministic coordinates and data-driven rendering. |
| Deck-like content | PPTX or HTML slides, then export | The artifact is presentation-first. |
| High-design editorial piece | Figma/InDesign/manual layout | Automation is best used for content prep and QA, not full art direction. |

HTML/CSS + WeasyPrint is a strong default when the PDF has 1-30 pages, colorful hierarchy, cards, tables, recurring sections, and mixed CJK/English text.

## 3. Prepare Content

Create `content.md` with:

- one H1 title,
- short context or subtitle,
- clear H2 page or section blocks,
- tables only where comparison matters,
- callouts for key messages,
- captions for charts or diagrams,
- explicit placeholders for missing data,
- no local private paths or personal run notes.

Before styling, check whether the reading order already works as plain Markdown.

## 4. Create Visual Spec

Create or update `layout_profile.json` with reusable defaults:

- page size and orientation,
- margin system,
- font stack,
- color palette,
- header/footer behavior,
- section spacing and radius,
- table/card rhythm.

Create `visual_spec.json` with project-specific details:

- title and subtitle,
- language,
- page title scale,
- table/card style,
- image/chart placement rules,
- file-size and public-sharing limits.

## 5. Build Project

Use the starter project for a neutral baseline:

```bash
python3 /path/to/pdf-creation-toolkit/scripts/create_pdf_project.py ./my-pdf-project
cd ./my-pdf-project
python3 build_pdf.py --html-only
python3 build_pdf.py
```

If the user has initialized defaults:

```bash
python3 /path/to/pdf-creation-toolkit/scripts/create_pdf_project.py ./my-pdf-project --profile ./layout_profile.json
```

Inspect HTML before rendering PDF. This catches hierarchy, overflow, and spacing problems faster than repeated PDF-only rendering.

## 6. QA

Run structural checks and then visual checks:

```bash
python3 /path/to/pdf-creation-toolkit/scripts/qa_pdf.py dist/output.pdf --preview-dir dist/preview
```

Use the generated preview images for visual inspection. Do not rely only on a successful renderer exit code.

## 7. Package

For public sharing, package only runtime materials:

- `SKILL.md`
- `agents/openai.yaml`
- required scripts
- required references
- required assets or starter templates

Exclude generated one-off PDFs unless they are intentionally generic samples. Exclude raw conversations, personal usage history, platform-specific prompt transcripts, local paths, cache folders, hidden files, and temporary previews.
