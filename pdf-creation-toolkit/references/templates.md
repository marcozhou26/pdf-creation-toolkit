# Templates And Page Patterns

Use this reference when drafting `content.md`, `layout_profile.json`, `visual_spec.json`, or page layouts.

## Content Template

```markdown
# Document Title

> Subtitle or one-sentence promise.

## 1. Why This Matters

Opening context. Keep the reader's problem visible.

## 2. Core Map Or Framework

Explain the model, dimensions, steps, or categories.

| Dimension | Meaning | Reader Action |
| --- | --- | --- |
| Example | What it indicates | What to do next |

## 3. Practical Examples

- Example 1
- Example 2
- Example 3

## 4. Operating Checklist

- Decision or action
- Owner or trigger
- Evidence or input

## 5. Closing

Summarize the shift in judgment or behavior.
```

## Layout Profile Template

```json
{
  "profile_name": "team-default",
  "page": {
    "page_size": "A4",
    "orientation": "portrait",
    "page_margin": "16mm 15mm"
  },
  "colors": {
    "text": "#172033",
    "muted": "#64748B",
    "accent": "#2563EB",
    "secondary": "#F97316",
    "background": "#F8FAFC",
    "surface": "#FFFFFF",
    "border": "#E2E8F0"
  },
  "typography": {
    "font_stack": "'Noto Sans CJK SC', 'PingFang SC', 'Microsoft YaHei', Arial, sans-serif",
    "body_font_size": "10.5pt",
    "line_height": 1.55
  },
  "chrome": {
    "header_left": "",
    "header_right": "",
    "footer_left": "Public PDF Toolkit",
    "footer_right": "page"
  },
  "layout": {
    "section_padding": "6mm",
    "section_gap": "7mm",
    "section_radius": "6px"
  }
}
```

## Visual Spec Template

```json
{
  "title": "Document Title",
  "subtitle": "Short subtitle",
  "language": "en",
  "profile": {
    "colors": {
      "accent": "#2563EB"
    }
  }
}
```

## Page Patterns

### Cover

Use for public-facing or classroom PDFs.

- H1: literal title, not a slogan.
- Subtitle: one or two lines that explain use.
- Metadata: date, version, audience, or owner only when shareable.
- Avoid private author names unless explicitly requested.

### Framework Map

Use when the PDF explains a model or dimensions.

- One compact definition above the map.
- Matrix or step diagram in the center.
- Short reading instructions below.
- Keep labels short enough to survive PDF rendering.

### Checklist

Use when the reader must act.

- Use verb-led items.
- Group by stage, role, or trigger.
- Add "input" and "output" columns when operational clarity matters.

### Comparison Table

Use when the reader must choose between options.

- Keep 3-5 columns.
- Use a stable first column such as "Option" or "Stage".
- Highlight the recommended option with one accent color, not a rainbow.

### Evidence Or Data Page

Use when the PDF includes figures.

- Put the conclusion above the chart.
- Put source and calculation notes below.
- Include units and denominators.
- Never hide uncertain data behind decorative design.

### Closing Page

Use for synthesis, next action, or handoff.

- Repeat the core decision or behavior shift.
- Provide next steps.
- Avoid motivational filler unless the user's brief calls for it.

## Layout Rules

- Keep one dominant message per page.
- Use cards for repeated items, not for every section.
- Avoid nested cards.
- Use stable dimensions for matrices, tables, and icon rows.
- Keep line length readable: roughly 55-80 Latin characters or a comfortable CJK measure.
- Prefer real text over text embedded in images.
- Use SVG icons when emoji may render as tofu boxes.
- For CJK PDFs, test actual rendered pages before delivery.
