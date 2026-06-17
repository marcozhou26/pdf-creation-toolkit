# Customization Variables

Use this reference when the user wants their PDF outputs to feel distinct, reusable, or brand-aware without hard-coding one fixed design.

## Configuration Layers

The toolkit uses two JSON layers:

| Layer | File | Purpose |
| --- | --- | --- |
| Shared defaults | `layout_profile.json` | User or team style: colors, fonts, page setup, headers, footers, and rhythm. |
| Project overrides | `visual_spec.json` | One PDF's title, subtitle, language, and local exceptions. |

Precedence:

1. built-in defaults,
2. `layout_profile.json`,
3. `visual_spec.json`.

Use `layout_profile.json` for things the user expects to repeat. Use `visual_spec.json` for one-off adjustments.

## Initialization Action

After import/install or at first use, create a reusable profile:

```bash
python3 scripts/init_pdf_profile.py ./layout_profile.json
```

Useful variants:

```bash
python3 scripts/init_pdf_profile.py ./layout_profile.json --preset warm --footer-left "Team Playbook"
python3 scripts/init_pdf_profile.py ./layout_profile.json --accent-color "#0F766E" --font-stack "'Noto Sans CJK SC', Arial, sans-serif"
python3 scripts/init_pdf_profile.py ./layout_profile.json --page-size A4 --orientation portrait --page-margin "18mm 16mm"
```

Then create projects with:

```bash
python3 scripts/create_pdf_project.py ./my-pdf-project --profile ./layout_profile.json
```

## Editable Variable Groups

### Colors

Edit the `colors` object:

```json
{
  "colors": {
    "text": "#172033",
    "muted": "#64748B",
    "accent": "#2563EB",
    "secondary": "#F97316",
    "background": "#F8FAFC",
    "surface": "#FFFFFF",
    "border": "#E2E8F0"
  }
}
```

Guidance:

- Use `accent` for section headings and table headers.
- Use `secondary` sparingly for callouts.
- Keep `background`, `surface`, and `border` quiet so the PDF remains readable.
- Avoid changing every color for every project; this makes a toolkit feel unstable.

### Typography

Edit the `typography` object:

```json
{
  "typography": {
    "font_stack": "'Noto Sans CJK SC', 'PingFang SC', 'Microsoft YaHei', Arial, sans-serif",
    "body_font_size": "10.5pt",
    "line_height": 1.55,
    "h1_font_size": "30pt",
    "h2_font_size": "17pt",
    "h3_font_size": "12pt",
    "subtitle_font_size": "13pt"
  }
}
```

Guidance:

- For public CJK PDFs, prefer open CJK fonts such as Noto Sans CJK or Source Han Sans.
- Keep body size and line height balanced; CJK-heavy documents usually need more line height than dense English reports.
- Do not use viewport-based font sizing in PDF templates.

### Header And Footer

Edit the `chrome` object:

```json
{
  "chrome": {
    "header_left": "",
    "header_right": "",
    "footer_left": "PDF Creation Toolkit",
    "footer_right": "page",
    "header_footer_color": "#64748B",
    "header_footer_font_size": "8pt"
  }
}
```

Guidance:

- Use `footer_right: "page"` to render the page number.
- Keep public footer text neutral and non-personal.
- If headers are enabled, increase top page margin so they do not crowd content.

### Page Setup

Edit the `page` object:

```json
{
  "page": {
    "page_size": "A4",
    "orientation": "portrait",
    "page_margin": "16mm 15mm"
  }
}
```

Guidance:

- Use A4 portrait for printable reports and handouts.
- Use landscape only for wide matrices or dashboard-style pages.
- Increase margins for long-form reading; reduce only for dense operational pages.

### Layout Rhythm

Edit the `layout` object:

```json
{
  "layout": {
    "section_padding": "6mm",
    "section_gap": "7mm",
    "section_radius": "6px",
    "paragraph_gap": "3.6mm",
    "list_indent": "5mm",
    "table_margin": "3mm 0 5mm",
    "table_cell_padding": "2.5mm",
    "table_header_font_size": "9pt",
    "blockquote_padding": "4mm 5mm",
    "blockquote_gap": "7mm"
  }
}
```

Guidance:

- Use smaller radius for formal reports and larger radius for teaching materials.
- Increase `section_gap` when pages feel crowded.
- Reduce table padding only after checking legibility in rendered PDF previews.

## Project Overrides

Keep `visual_spec.json` short:

```json
{
  "title": "Quarterly Operating Review",
  "subtitle": "Executive briefing",
  "language": "en",
  "profile": {
    "colors": {
      "accent": "#0F766E"
    }
  }
}
```

The nested `profile` object is optional and should contain only exceptions for that PDF.

## QA Rules

- Render `dist/output.html` first and inspect the visual effect of profile changes.
- Render the PDF after HTML looks acceptable.
- Check first, middle, and last pages after changing margins, headers, footers, or font sizes.
- Run public package audit before sharing any initialized profile outside the user's environment.
