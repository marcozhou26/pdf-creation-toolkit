# Production Notes

Use this reference for environment setup, fonts, rendering behavior, and troubleshooting.

## Baseline Environment

Recommended tools:

- Python 3.9 or newer
- WeasyPrint for HTML/CSS to PDF rendering
- qpdf for structural validation
- poppler tools such as `pdfinfo` and `pdftoppm` for metadata and previews
- Pillow for image preparation when needed

Install examples:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install weasyprint pillow
```

On macOS, WeasyPrint may require system libraries such as cairo and pango. On Linux, install the platform's cairo, pango, and CJK font packages. On Windows, GTK runtime setup may be required.

## Font Guidance

For CJK-heavy PDFs, prefer fonts with broad coverage:

- Noto Sans CJK
- Source Han Sans
- PingFang SC on macOS for local-only work
- Microsoft YaHei on Windows for local-only work

For public distribution, avoid relying on proprietary local fonts unless the recipient environment is known. Prefer open fonts or render and inspect the final PDF on the machine that will produce it.

Use a CSS font stack like:

```css
font-family: "Noto Sans CJK SC", "PingFang SC", "Microsoft YaHei", Arial, sans-serif;
```

## WeasyPrint Strengths

WeasyPrint is useful when the document needs:

- controlled print page size,
- CSS-driven hierarchy,
- cards and colored panels,
- repeated headers and footers,
- CJK text rendering,
- simple tables,
- reusable templates.

## WeasyPrint Limits

Watch for:

- JavaScript not executing,
- complex charts needing pre-rendered images,
- huge tables requiring manual page strategy,
- emoji or color font glyphs rendering poorly,
- CSS features that browsers support but WeasyPrint does not.

When in doubt, render a small proof page before building the full PDF.

## QA Commands

```bash
qpdf --check dist/output.pdf
pdfinfo dist/output.pdf
pdftoppm -png -f 1 -l 3 dist/output.pdf dist/preview/page
```

If these tools are missing, use `scripts/qa_pdf.py` anyway; it will report which checks were skipped.

## Common Problems

| Symptom | Likely Cause | Fix |
| --- | --- | --- |
| Missing glyph boxes | Font does not cover the character set | Change font stack and re-render. |
| Table overflow | Too many columns or no fixed layout | Reduce columns, shrink labels, use fixed table layout. |
| Footer overlaps body | Margin too small | Increase bottom margin or footer offset. |
| Cards split awkwardly | Page-break rules missing | Add `break-inside: avoid` to repeated blocks. |
| PDF is too large | Large PNGs or embedded images | Resize or compress images before embedding. |
| Headings orphaned | Section starts near page bottom | Add break rules before major sections. |
| Colors feel noisy | Too many accents | Keep one primary accent and one secondary accent. |

## Public Sharing Rules

Before packaging:

- remove generated outputs from private runs,
- remove local absolute paths,
- remove specific AI platform names unless required,
- remove personal usage records,
- remove metadata authors from PDFs when public,
- remove hidden files and caches,
- scan with `scripts/audit_public_package.py`.
