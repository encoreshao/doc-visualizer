---
name: doc-visualizer
description: "Transforms one or more markdown files into an interactive, browser-based learning page. Reads docs, generates an overview, learning objectives, key concepts grid, Mermaid concept map, collapsible content sections, and a quick-reference summary, then opens the result in the local browser. Triggered when a user asks to visualize, explain, or learn from markdown files. Also handles refresh requests to rebuild the view."
---

## Purpose

To read one or more markdown files, deeply analyze their content, and produce a single
self-contained HTML learning page that helps the user quickly grasp the purpose, structure,
and key ideas of the documentation. The page opens automatically in the user's local browser.

## Trigger phrases

- "visualize this doc / these docs"
- "help me understand / learn from this markdown"
- "open a view for …"
- "explain this doc in browser"
- "generate a doc view"
- Refresh: "refresh the view", "regenerate with focus on X", "update the visualization"

---

## Workflow

### Step 1 — Read the files

Use the Read tool on each markdown file path the user provides. Capture the full content.
If a path is relative, resolve it against the user's working directory.

### Step 2 — Analyze the content

Before writing any HTML, internally derive:

**Title** — the top-level `# Heading` of the first file, or the filename stem.

**Overview** (2–4 sentences) — what these docs are about and their primary purpose.

**Learning Objectives** (3–6 bullet points) — what the reader will be able to do or understand after reading. Start each with an action verb (e.g., "Understand…", "Configure…", "Apply…").

**Key Concepts** (6–12 terms) — the most important terms, commands, or concepts introduced. For each: a short term/label (≤5 words) and a one-line definition (≤15 words).

**Mermaid Concept Map** — a `graph TD` (or `flowchart TD`) Mermaid diagram showing how the major concepts relate. Keep it readable: 6–14 nodes, meaningful edge labels. If the docs describe a process or sequence, use `sequenceDiagram` instead. Example:
```
graph TD
    A[Core Concept] --> B[Sub-Concept 1]
    A --> C[Sub-Concept 2]
    B --> D[Detail]
    C --> D
```

**Content Sections** — for each major `##` heading in the source markdown, produce:
- The section heading
- The raw markdown body for that section (to be rendered client-side)

**Quick Reference** (4–8 bullet points) — the most important takeaways a reader should remember. Format as `**Label**: explanation`.

### Step 3 — Build the HTML

Read the template at `{BASE_DIR}/assets/template.html`, where `{BASE_DIR}` is the base directory shown at the top of this skill (e.g. `Base directory for this skill: /path/to/doc-visualizer`).

Produce a complete HTML string by replacing every `{{PLACEHOLDER}}` with the generated content:

| Placeholder | Content |
|---|---|
| `{{TITLE}}` | Document title (appears in `<title>` and `<h1>`) |
| `{{FILE_COUNT}}` | Number of input files |
| `{{DATE}}` | Today's date, e.g. `April 3, 2026` |
| `{{OVERVIEW}}` | 2–4 sentence overview paragraph |
| `{{OBJECTIVES}}` | One `<li>` per learning objective |
| `{{CONCEPTS}}` | One `.concept-chip` div per key concept (see format below) |
| `{{MERMAID_DIAGRAM}}` | Mermaid diagram source (no surrounding code fences — goes directly inside `.mermaid`) |
| `{{CONTENT_SECTIONS}}` | One `.content-section` per major heading (see format below) |
| `{{QUICK_REF}}` | One `.qr-item` div per quick-reference item (see format below) |

**Objectives format** — each item is an `<li>` with a numbered badge:
```html
<li><span class="obj-num">1</span>Understand how X works at a high level.</li>
<li><span class="obj-num">2</span>Configure Y for your project.</li>
```

**Concept chip format:**
```html
<div class="concept-chip">
  <div class="term">Term Name</div>
  <div class="def">One-line definition here.</div>
</div>
```

**Content section format** (collapsible, starts open):
```html
<div class="content-section">
  <div class="sec-hdr">
    <span class="file-tag">filename.md</span>
    <h3>Section Heading</h3>
    <span class="chevron">
      <svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M19 9l-7 7-7-7"/></svg>
    </span>
  </div>
  <div class="sec-body md" data-md="ESCAPED_MARKDOWN"></div>
</div>
```

Omit the `file-tag` span when there is only one source file. For each content section, embed the raw markdown in the `data-md` attribute (HTML-escape: `&` → `&amp;`, `"` → `&quot;`, `<` → `&lt;`, `>` → `&gt;`). The template JS renders all `[data-md]` elements automatically.

**Quick reference format** — each item is a `.qr-item` inside the `.quick-ref-grid`:
```html
<div class="qr-item"><span class="qr-dot"></span><span class="qr-text"><strong>Label:</strong> explanation text.</span></div>
```

### Step 4 — Save and open

1. Write the complete HTML to `/tmp/doc-view-{slug}.html` where `{slug}` is the title lowercased, spaces replaced by hyphens, non-alphanumeric chars removed (e.g., `/tmp/doc-view-getting-started.html`).
2. Run the opener script using `{BASE_DIR}` from the skill header:
   ```bash
   python3 {BASE_DIR}/scripts/open_browser.py /tmp/doc-view-{slug}.html
   ```
3. Tell the user the browser was opened and they can ask to refresh at any time.

---

## Handling refresh requests

When the user says "refresh", "regenerate", "update the view", or "redo with focus on X":

1. Re-read the same markdown files (or new ones if specified).
2. Re-run the full analysis, incorporating the user's new focus if given.
3. Overwrite the same `/tmp/doc-view-{slug}.html` path.
4. Run `open_browser.py` again — the browser reloads the local file.

---

## Tips for good output

- For long files (>500 lines), focus content sections on top-level `##` headings only.
- For multiple files, treat them as a unified set. Merge concepts into one map. Each file gets its own top-level collapsible content section.
- Mermaid diagrams must be **valid Mermaid syntax** — quote labels with special chars: `A["Complex Label"]`.
- Quick Reference items should be the sticky notes the user takes away — tightly focused.
