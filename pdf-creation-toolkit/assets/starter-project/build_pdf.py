#!/usr/bin/env python3
"""Render content.md plus layout profile/spec files to HTML and optionally PDF."""

import argparse
import copy
import html
import json
import sys
from pathlib import Path


DEFAULT_SPEC = {
    "title": "Untitled PDF",
    "subtitle": "",
    "language": "en",
    "page_size": "A4",
    "orientation": "portrait",
    "page_margin": "16mm 15mm",
    "font_stack": "Arial, sans-serif",
    "body_font_size": "10.5pt",
    "line_height": 1.55,
    "h1_font_size": "30pt",
    "h2_font_size": "17pt",
    "h3_font_size": "12pt",
    "subtitle_font_size": "13pt",
    "text_color": "#172033",
    "muted_color": "#64748B",
    "accent_color": "#2563EB",
    "secondary_color": "#F97316",
    "background_color": "#F8FAFC",
    "surface_color": "#FFFFFF",
    "border_color": "#E2E8F0",
    "header_left": "",
    "header_right": "",
    "footer_left": "PDF Creation Toolkit",
    "footer_right": "page",
    "header_footer_color": "#64748B",
    "header_footer_font_size": "8pt",
    "section_padding": "6mm",
    "section_gap": "7mm",
    "section_radius": "6px",
    "paragraph_gap": "3.6mm",
    "list_indent": "5mm",
    "table_margin": "3mm 0 5mm",
    "table_cell_padding": "2.5mm",
    "table_header_font_size": "9pt",
    "blockquote_padding": "4mm 5mm",
    "blockquote_gap": "7mm",
}


PROFILE_MAP = {
    ("page", "page_size"): "page_size",
    ("page", "orientation"): "orientation",
    ("page", "page_margin"): "page_margin",
    ("typography", "font_stack"): "font_stack",
    ("typography", "body_font_size"): "body_font_size",
    ("typography", "line_height"): "line_height",
    ("typography", "h1_font_size"): "h1_font_size",
    ("typography", "h2_font_size"): "h2_font_size",
    ("typography", "h3_font_size"): "h3_font_size",
    ("typography", "subtitle_font_size"): "subtitle_font_size",
    ("colors", "text"): "text_color",
    ("colors", "muted"): "muted_color",
    ("colors", "accent"): "accent_color",
    ("colors", "secondary"): "secondary_color",
    ("colors", "background"): "background_color",
    ("colors", "surface"): "surface_color",
    ("colors", "border"): "border_color",
    ("chrome", "header_left"): "header_left",
    ("chrome", "header_right"): "header_right",
    ("chrome", "footer_left"): "footer_left",
    ("chrome", "footer_right"): "footer_right",
    ("chrome", "header_footer_color"): "header_footer_color",
    ("chrome", "header_footer_font_size"): "header_footer_font_size",
    ("layout", "section_padding"): "section_padding",
    ("layout", "section_gap"): "section_gap",
    ("layout", "section_radius"): "section_radius",
    ("layout", "paragraph_gap"): "paragraph_gap",
    ("layout", "list_indent"): "list_indent",
    ("layout", "table_margin"): "table_margin",
    ("layout", "table_cell_padding"): "table_cell_padding",
    ("layout", "table_header_font_size"): "table_header_font_size",
    ("layout", "blockquote_padding"): "blockquote_padding",
    ("layout", "blockquote_gap"): "blockquote_gap",
}


def escape(value):
    return html.escape(str(value), quote=True)


def css_string(value):
    text = str(value).replace("\\", "\\\\").replace('"', '\\"')
    return '"' + text + '"'


def css_content(value):
    if value in ("page", "{page}", "counter(page)"):
        return "counter(page)"
    if value in (None, ""):
        return '""'
    return css_string(value)


def merge_dict(base, override):
    merged = copy.deepcopy(base)
    for key, value in override.items():
        if (
            isinstance(value, dict)
            and isinstance(merged.get(key), dict)
        ):
            merged[key] = merge_dict(merged[key], value)
        else:
            merged[key] = value
    return merged


def profile_to_spec(profile):
    flat = {}
    for (section, key), target in PROFILE_MAP.items():
        value = profile.get(section, {}).get(key)
        if value is not None:
            flat[target] = value
    return flat


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def is_table_separator(line):
    stripped = line.strip()
    if "|" not in stripped:
        return False
    cells = [cell.strip() for cell in stripped.strip("|").split("|")]
    return bool(cells) and all(set(cell) <= {"-", ":"} and "-" in cell for cell in cells)


def split_table_row(line):
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def render_table(lines):
    headers = split_table_row(lines[0])
    rows = [split_table_row(line) for line in lines[2:]]
    out = ["<table>", "<thead><tr>"]
    for header in headers:
        out.append("<th>{0}</th>".format(escape(header)))
    out.append("</tr></thead><tbody>")
    for row in rows:
        out.append("<tr>")
        for index in range(len(headers)):
            value = row[index] if index < len(row) else ""
            out.append("<td>{0}</td>".format(escape(value)))
        out.append("</tr>")
    out.append("</tbody></table>")
    return "\n".join(out)


def render_inline(text):
    escaped = escape(text)
    escaped = escaped.replace("**", "__BOLD_MARK__")
    parts = escaped.split("__BOLD_MARK__")
    if len(parts) >= 3:
        rebuilt = []
        bold = False
        for part in parts:
            rebuilt.append("<strong>{0}</strong>".format(part) if bold else part)
            bold = not bold
        return "".join(rebuilt)
    return escaped


def markdown_to_html(markdown):
    lines = markdown.splitlines()
    output = []
    index = 0
    in_section = False
    while index < len(lines):
        line = lines[index]
        stripped = line.strip()

        if not stripped:
            index += 1
            continue

        if index + 1 < len(lines) and "|" in line and is_table_separator(lines[index + 1]):
            table_lines = [line, lines[index + 1]]
            index += 2
            while index < len(lines) and "|" in lines[index].strip():
                table_lines.append(lines[index])
                index += 1
            output.append(render_table(table_lines))
            continue

        if stripped.startswith("# "):
            output.append("<h1>{0}</h1>".format(render_inline(stripped[2:].strip())))
            index += 1
            continue
        if stripped.startswith("## "):
            if in_section:
                output.append("</section>")
            output.append("<section><h2>{0}</h2>".format(render_inline(stripped[3:].strip())))
            in_section = True
            index += 1
            continue
        if stripped.startswith("### "):
            output.append("<h3>{0}</h3>".format(render_inline(stripped[4:].strip())))
            index += 1
            continue
        if stripped.startswith(">"):
            output.append(
                "<blockquote>{0}</blockquote>".format(
                    render_inline(stripped.lstrip("> ").strip())
                )
            )
            index += 1
            continue
        if stripped in {"---", "***"}:
            output.append("<hr>")
            index += 1
            continue
        if stripped.startswith("- "):
            output.append("<ul>")
            while index < len(lines) and lines[index].strip().startswith("- "):
                item = lines[index].strip()[2:].strip()
                output.append("<li>{0}</li>".format(render_inline(item)))
                index += 1
            output.append("</ul>")
            continue

        paragraph = [stripped]
        index += 1
        while index < len(lines):
            nxt = lines[index].strip()
            if not nxt or nxt.startswith(("#", ">", "- ")) or nxt in {"---", "***"}:
                break
            if index + 1 < len(lines) and "|" in nxt and is_table_separator(lines[index + 1]):
                break
            paragraph.append(nxt)
            index += 1
        output.append("<p>{0}</p>".format(render_inline(" ".join(paragraph))))

    if in_section:
        output.append("</section>")
    return "\n".join(output)


def build_css(spec):
    values = dict(spec)
    values["header_left_content"] = css_content(spec.get("header_left"))
    values["header_right_content"] = css_content(spec.get("header_right"))
    values["footer_left_content"] = css_content(spec.get("footer_left"))
    values["footer_right_content"] = css_content(spec.get("footer_right"))
    return """
@page {{
  size: {page_size} {orientation};
  margin: {page_margin};
  @top-left {{
    content: {header_left_content};
    color: {header_footer_color};
    font-size: {header_footer_font_size};
  }}
  @top-right {{
    content: {header_right_content};
    color: {header_footer_color};
    font-size: {header_footer_font_size};
  }}
  @bottom-left {{
    content: {footer_left_content};
    color: {header_footer_color};
    font-size: {header_footer_font_size};
  }}
  @bottom-right {{
    content: {footer_right_content};
    color: {header_footer_color};
    font-size: {header_footer_font_size};
  }}
}}
* {{ box-sizing: border-box; }}
body {{
  font-family: {font_stack};
  color: {text_color};
  background: {background_color};
  font-size: {body_font_size};
  line-height: {line_height};
}}
h1 {{
  margin: 0 0 8mm;
  color: {text_color};
  font-size: {h1_font_size};
  line-height: 1.08;
}}
h2 {{
  color: {accent_color};
  margin: 0 0 4mm;
  font-size: {h2_font_size};
  line-height: 1.2;
}}
h3 {{
  margin: 5mm 0 2mm;
  font-size: {h3_font_size};
}}
p {{ margin: 0 0 {paragraph_gap}; }}
blockquote {{
  margin: 0 0 {blockquote_gap};
  padding: {blockquote_padding};
  border-left: 4px solid {secondary_color};
  background: {surface_color};
  color: {muted_color};
}}
section {{
  break-inside: avoid;
  margin: 0 0 {section_gap};
  padding: {section_padding};
  background: {surface_color};
  border: 1px solid {border_color};
  border-radius: {section_radius};
}}
ul {{ margin: 0 0 4mm {list_indent}; padding: 0; }}
li {{ margin: 0 0 1.8mm; }}
table {{
  width: 100%;
  border-collapse: collapse;
  margin: {table_margin};
  background: {surface_color};
  table-layout: fixed;
}}
th {{
  background: {accent_color};
  color: white;
  text-align: left;
  padding: {table_cell_padding};
  font-size: {table_header_font_size};
}}
td {{
  border: 1px solid {border_color};
  padding: {table_cell_padding};
  vertical-align: top;
  word-break: break-word;
}}
hr {{
  border: 0;
  border-top: 1px solid {border_color};
  margin: 6mm 0;
}}
.cover {{
  margin-bottom: 8mm;
  padding: 9mm 0 5mm;
  border-bottom: 3px solid {accent_color};
}}
.subtitle {{
  color: {muted_color};
  font-size: {subtitle_font_size};
  margin: 0;
}}
""".format(**values)


def build_html(content, spec):
    css = build_css(spec)
    body = markdown_to_html(content)
    return """<!doctype html>
<html lang="{language}">
<head>
  <meta charset="utf-8">
  <title>{title}</title>
  <style>{css}</style>
</head>
<body>
  <div class="cover">
    <h1>{title}</h1>
    <p class="subtitle">{subtitle}</p>
  </div>
  {body}
</body>
</html>
""".format(
        language=escape(spec.get("language", "en")),
        title=escape(spec.get("title", "Untitled PDF")),
        subtitle=escape(spec.get("subtitle", "")),
        css=css,
        body=body,
    )


def load_spec(spec_path, profile_path=None):
    spec = dict(DEFAULT_SPEC)

    if profile_path and profile_path.exists():
        spec.update(profile_to_spec(load_json(profile_path)))

    project_profile = spec_path.parent / "layout_profile.json"
    if project_profile.exists() and project_profile != profile_path:
        spec.update(profile_to_spec(load_json(project_profile)))

    project_spec = load_json(spec_path)
    nested_profile = project_spec.pop("profile", None)
    if nested_profile:
        spec.update(profile_to_spec(nested_profile))
    spec.update(project_spec)
    return spec


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--content", default="content.md")
    parser.add_argument("--spec", default="visual_spec.json")
    parser.add_argument("--profile", default="layout_profile.json")
    parser.add_argument("--html-out", default="dist/output.html")
    parser.add_argument("--out", default="dist/output.pdf")
    parser.add_argument("--html-only", action="store_true")
    args = parser.parse_args()

    content_path = Path(args.content)
    spec_path = Path(args.spec)
    profile_path = Path(args.profile) if args.profile else None
    html_out = Path(args.html_out)
    pdf_out = Path(args.out)

    content = content_path.read_text(encoding="utf-8")
    spec = load_spec(spec_path, profile_path)
    html_text = build_html(content, spec)

    html_out.parent.mkdir(parents=True, exist_ok=True)
    html_out.write_text(html_text, encoding="utf-8")
    print("Wrote HTML: {0}".format(html_out))

    if args.html_only:
        return 0

    try:
        from weasyprint import HTML
    except ImportError:
        print(
            "WeasyPrint is not installed. HTML was written; install requirements.txt to render PDF.",
            file=sys.stderr,
        )
        return 2

    pdf_out.parent.mkdir(parents=True, exist_ok=True)
    HTML(filename=str(html_out)).write_pdf(str(pdf_out))
    print("Wrote PDF: {0}".format(pdf_out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
