# doc-visualizer

A Claude Code skill that transforms one or more markdown files into an interactive, browser-based learning page — complete with an overview, learning objectives, key concepts grid, Mermaid concept map, collapsible content sections, and a quick-reference summary.

## What it does

Say "visualize this doc" (or any trigger phrase below) and Claude will:

1. Read your markdown file(s)
2. Analyze the content — title, overview, objectives, key concepts, concept map
3. Generate a polished self-contained HTML page using the bundled template
4. Open it automatically in your browser

## Trigger phrases

- `visualize this doc` / `visualize these docs`
- `help me understand this markdown`
- `open a view for <file>`
- `explain this doc in browser`
- `generate a doc view`
- `refresh the view` / `regenerate with focus on X`

## Install (one command)

```bash
git clone https://github.com/encoreshao/doc-visualizer ~/.claude/skills/doc-visualizer
```

That's it. No configuration needed — Claude Code picks up skills automatically from `~/.claude/skills/`.

## Requirements

- [Claude Code](https://claude.ai/code) CLI
- Python 3 (for the browser-open script — ships with macOS and most Linux distros)
- Internet access (the generated page loads Mermaid, marked.js, and highlight.js from CDN)

## Usage

```
you: visualize this doc README.md
claude: [reads file, generates HTML, opens browser]

you: refresh the view with focus on the installation steps
claude: [regenerates and reopens]
```

## File structure

```
doc-visualizer/
├── SKILL.md              # Skill instructions for Claude
├── assets/
│   └── template.html     # Self-contained HTML template with CSS/JS
└── scripts/
    └── open_browser.py   # Cross-platform browser opener
```

## License

MIT
