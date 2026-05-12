# augury-iot-mcp — Presentation Deck

8-slide HTML deck introducing `augury-iot-mcp` to Sense & Connect engineers.

## View

Open `index.html` in any browser. No build step.

```bash
open index.html
# or serve locally:
python serve.py
```

Navigation: **← →** arrow keys or space · bottom nav bar · scroll

## Contents

| File | Purpose |
|------|---------|
| `index.html` | Self-contained deck (CSS + slides + JS) |
| `SPEC.md` | Deck design notes, slide map, constraints |
| `speaker-notes.html` | Per-slide speaker notes + story arc |
| `README.md` | This file |

## Slides

1. **Cover** — 40 tools. One thread.
2. **The gap** — Cursor knows code; IoT devices speak data
3. **Philosophy** — Dumb tools, smart AI (tool vs skill)
4. **Architecture** — Cursor ↔ stdio ↔ 40 tools + config
5. **Tool catalog** — 40 tools across 11 categories
6. **Use case** — Cassia OTA investigation (March 2026)
7. **Skills** — The 6 skills that compose primitives into workflows
8. **Safety + get started** — Production-safe defaults + onboarding

## Source repo

`~/Repos/augury-iot-mcp` — all claims in this deck point to real files there.

## Prior art

Evolved from the March 2026 Google Slides developer intro (`augury-iot-mcp` — internal).
Same spirit, polished template chrome from `agentic-engineering-harness`.
