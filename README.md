# Presentations

Decks I've authored or co-authored, kept here for re-use, evolution, and design-system reuse.

## Index

| Deck | Audience · Date | One-line |
|---|---|---|
| [`agentic-engineering-harness/`](./agentic-engineering-harness/) | GenAI Guild · 2026-05 | An IoT engineering harness for the agentic era — `iot-ralph-loop` as the hardware-IoT realization of Agentic DITC. |

## Conventions

- Each deck lives in its own subfolder.
- Each subfolder is self-contained: `index.html` (the deck), `SPEC.md` (design rationale), `README.md` (editing workflow), `preview.pdf` (current export), and any per-deck assets (`_diagrams/`, `_assets/`, etc.).
- The deck HTML is single-file by convention — no build step required to view, just `open index.html`.
- The design tokens at the top of each deck's `index.html` (the `:root { --ink, --paper, --accent, --display, --mono, ... }` block) are the template starting point for new decks.

## Bootstrapping a new deck

Copy the most recent deck's folder, rename it, and start from its `:root` design tokens + utility classes (`.chip`, `.fileref`, `.code-anchor`, `.role-card`, `.tech-chip`, `.ribbon`, `.evo-flow`, `.compare`).

```bash
cp -r agentic-engineering-harness new-deck-name
$EDITOR new-deck-name/index.html
```
