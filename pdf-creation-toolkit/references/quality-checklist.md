# Quality Checklist

Use this checklist before sending a PDF or sharing a PDF creation package.

## Content

- The title states the actual subject.
- The first page explains who the PDF is for and why it matters.
- The reading order is clear without the design.
- Each page has one dominant job.
- Tables and charts answer a reader question.
- Examples are generic or explicitly approved for sharing.
- Uncertain claims are marked.
- Missing inputs are named instead of invented.

## Visual Layout

- Page size and orientation match the delivery channel.
- Shared visual defaults are captured in `layout_profile.json`.
- One-off project changes are captured in `visual_spec.json`.
- Margins are calm and consistent.
- Body text is readable at actual PDF size.
- Headings do not overwhelm compact pages.
- Cards, tables, and callouts do not overlap.
- Tables do not clip at page edges.
- Repeated blocks avoid awkward page breaks.
- Footer and header are consistent.
- Page numbers are correct.
- Color accents guide attention rather than decorate everything.

## Technical

- HTML renders before PDF rendering.
- PDF opens in a normal viewer.
- `qpdf --check` passes when qpdf is available.
- `pdfinfo` page count matches expectation when available.
- Preview images are inspected for at least first, middle, and last pages.
- File size is reasonable for the delivery channel.
- Metadata does not expose private author or tool traces.
- Fonts render CJK and symbols correctly.

## Public Package

- No specific AI platform brand remains unless intentionally required.
- No personal names, handles, local paths, usage history, or private project titles remain.
- No raw conversation logs remain.
- No generated output from a private run is included as a default sample.
- No hidden files, caches, or temporary previews are included.
- Scripts use relative paths or user-provided paths.
- Example content is neutral and reusable.
- Initialized profiles do not include personal names or private project labels unless explicitly intended.
- The package contains only files required for the skill to work.

## Delivery Note

When reporting completion, mention:

- PDF path or reason rendering is blocked,
- source project path,
- whether QA passed,
- whether public audit passed,
- what dependencies were required or missing.
