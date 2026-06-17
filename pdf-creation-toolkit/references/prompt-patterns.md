# Prompt Patterns

Use these patterns when another AI pass is useful. Keep prompts tool-neutral and do not mention any specific AI platform unless the user explicitly asks for that platform.

## Content Design Prompt

```text
You are designing the content for a polished PDF.

Goal:
- Audience:
- Reading context:
- Intended action after reading:
- Target page count:
- Language:
- Source material:

Create:
1. A reader-first outline.
2. A page-by-page content plan.
3. Draft Markdown content suitable for HTML/CSS PDF rendering.
4. Tables or lists only where they improve scanning.
5. A list of missing facts or assets that must be confirmed.

Constraints:
- Do not invent private data.
- Mark uncertain claims clearly.
- Keep examples generic unless a real case is provided.
- Do not include local file paths, personal handles, or platform-specific references.
```

## Build Agent Prompt

```text
Build a local PDF project from the provided content and visual spec.

Inputs:
- content.md
- visual_spec.json
- required assets:

Output:
- dist/output.html
- dist/output.pdf, if the renderer is available
- dist/preview images, if preview tooling is available
- brief QA notes

Implementation:
- Use HTML/CSS plus WeasyPrint unless the brief requires another renderer.
- Render HTML first.
- Use real text, accessible headings, and consistent page chrome.
- Keep file paths relative to the project folder.
- Do not embed personal data, API keys, raw conversations, or non-shareable run logs.
```

## Visual QA Prompt

```text
Review this generated PDF as a finished artifact.

Check:
1. Does the first page explain the promise and audience quickly?
2. Is the reading order clear page by page?
3. Are headings, body text, tables, cards, and footers proportionate?
4. Are any lines clipped, overlapped, widowed, or too dense?
5. Are CJK characters, symbols, and icons rendering correctly?
6. Are colors restrained and meaningful?
7. Does each table or chart have a clear takeaway?
8. Are there any private paths, platform names, author traces, or one-off notes?

Return:
- blocking issues,
- polish issues,
- suggested fixes,
- pass/fail for public sharing.
```

## Public Package Audit Prompt

```text
Audit this PDF creation package for public distribution.

Look for:
- brand names that should not be present,
- personal names or handles,
- local absolute paths,
- raw conversation traces,
- generated output from a private run,
- API keys or tokens,
- hidden files and caches,
- example files that reveal a real client, student, company, or personal workflow.

Return a concise list of required removals and confirm when the package contains only reusable runtime material.
```
