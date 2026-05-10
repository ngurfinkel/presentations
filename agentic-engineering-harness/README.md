# An IoT engineering harness for the agentic era

GenAI Guild · Hardware-IoT realization of Agentic DITC.

A repo-owned, evidence-driven loop for autonomous platform bring-up. Phases, roles, validation contracts and self-evolution sit in code, not in prompts — so the runner (Cursor, Claude Code, Codex) can change without losing what we learned.

## What's in this folder

| File | Purpose |
|---|---|
| `index.html` | The deck. Single static HTML file, drag-and-drop into any browser. |
| `preview.pdf` | PDF export of the deck (22 pages — letter portrait, two pages per slide). Regenerate after edits via the command below. |
| `SPEC.md` | Design spec for the deck — purpose, audience, slide map, design tokens, code grounding. Read this before making structural changes. |
| `_diagrams/` | D2 diagram sources (`*.d2`) and rendered output (`*.svg`). Inlined into `index.html`. |
| `_diagrams/build.sh` | Rebuild all D2 SVGs from sources. Re-paste outputs into `index.html` after editing. |
| `_diagram-compare/` | Side-by-side comparison of Mermaid vs D2 vs hand-rolled SVG that informed the choice of D2 as the diagram engine. Kept as design rationale; not part of the deck. |

## How to view

```bash
open index.html        # or just drag-and-drop into a browser
```

Arrow keys / Space navigate between slides. Bottom-right button reveals the code-deep appendix.

## How to regenerate the PDF

```bash
google-chrome --headless --disable-gpu --no-sandbox \
  --no-pdf-header-footer --print-to-pdf=preview.pdf \
  --virtual-time-budget=4000 "file://$PWD/index.html"
```

## How to edit a diagram

```bash
# Edit the .d2 source
$EDITOR _diagrams/system-architecture.d2

# Rebuild all D2 SVGs
./_diagrams/build.sh

# Then paste the new SVG content from _diagrams/<name>.svg
# into index.html (search for the existing inline SVG block).
```

D2 binary install: `curl -fsSL https://d2lang.com/install.sh | sh -s -- --prefix /usr/local`. The build script honors a `D2` env var if your binary lives elsewhere.

## Design tokens

The full design system is in the `:root` CSS block at the top of `index.html`. Key variables:

```
--ink: #0E1116        --paper: #F8F7F4
--ink-mute: #8A8F99   --paper-2: #FFFFFF
--accent: #1E5BFF     --display: Inter
--ok: #0E7C3A         --mono: JetBrains Mono
--warn: #B45A00
--risk: #B42318
```

Lift the `:root` block + the utility classes (`.chip`, `.fileref`, `.code-anchor`, `.role-card`, `.tech-chip`, `.ribbon`) into a new HTML file to start the next deck from the same template.
