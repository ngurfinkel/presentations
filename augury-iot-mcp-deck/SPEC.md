# augury-iot-mcp — Deck Design Notes

**Date:** 2026-05-12  
**Author:** Nathan Gurfinkel  
**Subject:** Eight-slide deck introducing `augury-iot-mcp` to Sense & Connect engineers — MCP philosophy, tool catalog, a real investigation use case, and the skills layer.  
**Source repo grounding:** `~/Repos/augury-iot-mcp`

---

## 1. Purpose & audience

A polished HTML version of the March 2026 Google Slides developer intro, aligned to the spirit of the original but in the presentations template chrome. Primary audience: Sense & Connect engineers who have not yet installed or contributed to `augury-iot-mcp`.

Goal: explain the "dumb tools, smart AI" philosophy, show the real Cassia OTA investigation use case, and make it easy to get started and add new tools.

## 2. Constraints

- **Single self-contained HTML file** — viewable in any browser, no build step
- **Print-clean** — `Cmd/Ctrl+P` produces a usable PDF handout
- **Template-grade** — reuses the presentations chrome from `agentic-engineering-harness`
- **Code-grounded** — every claim points to a real file in `~/Repos/augury-iot-mcp`

## 3. Slide map

| # | Slide | Job | Real anchor |
|---|---|---|---|
| 1 | **Cover** | Establish identity: 40 tools, one thread | `README.md` |
| 2 | **The gap** | Problem: Cursor is blind to IoT device data | — |
| 3 | **Philosophy** | Dumb tools, smart AI — tool vs skill | `tools/core/registry.py`, `.cursor/skills/` |
| 4 | **Architecture** | Cursor ↔ stdio ↔ main.py — config | `~/.cursor/mcp.json`, `scripts/install_check.py` |
| 5 | **Tool catalog** | 40 tools, 11 categories | `TOOLS.md` |
| 6 | **Use case** | Cassia OTA investigation | worklog from March 2026 |
| 7 | **Skills** | The 6 skills — composing primitives | `.cursor/skills/*/SKILL.md` |
| 8 | **Safety + get started** | Production safety model + onboarding | `tools/core/safety.py`, `.env.example` |
| — | **Appendix** (toggle) | Code-deep reference | `registry.py`, `safety.py`, `requirements.txt`, `add-mcp-tool/SKILL.md` |

## 4. Slide count

**8 main slides** + collapsible appendix.

## 5. Prior art / spirit

Aligned to the March 2026 Google Slides developer intro (`augury-iot-mcp` — `1Ex8wRhJFFiA8XPFXLLoT2Gf5x5pm8SaEmHf7XHpCmOo`). Same structure:
- Setup walkthrough (→ architecture slide)
- MCP Philosophy: Dumb tools, smart AI (→ philosophy slide)
- Real use case: Cassia OTA investigation (→ use case slide)
- How to add tools + skills (→ safety + appendix)

## 6. Design system

Inherits from `agentic-engineering-harness`:
- Tokens: `--ink`, `--paper`, `--accent` (#1E5BFF), `--ok`, `--warn`, `--risk`
- Type: Inter Display + JetBrains Mono
- Components used: `.chip`, `.tech-strip`, `.compare`, `.walls`, `.role-grid`, `.role-flow`, `.cat-grid`, `.durable-list`, `.code-anchor`, `.term-window`, `.ask`, `.appendix`
