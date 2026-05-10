# GenAI Guild Deck — Design Spec

**Date:** 2026-05-06
**Author:** Nathan Gurfinkel (with brainstorming agent)
**Subject:** Rewrite of the *Agentic Engineering Harness* slide deck for the Augury GenAI Guild
**Source repo grounding:** `~/Repos/iot-ralph-loop` (`ralph_core` + `packs/augury_iot`)

---

## 1. Purpose & audience

A 15-minute presentation at the Augury **GenAI Guild** explaining `iot-ralph-loop`: an autonomous IoT development harness built as the hardware-IoT realization of the broader **Agentic DITC** (Developer-in-the-Center) vision authored by Serge Krul.

Primary beneficiaries: **hardware developers** working on `augury-node` / gateway today, EP firmware later. Secondary audience: cloud-side engineers running parallel agentic initiatives — the deck must explicitly position this work as *complementary* to Agentic DITC, not competing.

Goal of the talk: convince the room that this approach is real, runs today on a physical board, and is worth collaborating on. Concrete asks: shared knowledge layer, shared MCP primitives, shared evidence schema.

## 2. Constraints

- **Single self-contained HTML file** — viewable in any browser, no build step
- **Print-clean** — `Cmd/Ctrl+P` produces a usable PDF handout
- **Template-grade** — must be reusable as the chrome for all future presentations by this author. Implies a real design system (tokens, archetypes, slide types), not just CSS for one talk
- **Code-grounded** — every concrete claim points to a real file in `iot-ralph-loop`. No fictional commands, fictional spec names, or fictional verdict shapes
- **Attribution-correct** — credits Karpathy, Huntley/Carson, Anthropic, Cursor, Osmani, ccunpacked.dev where their ideas show up in the work

## 3. Non-goals

- Not a tutorial: the deck does not teach how to write a spec or extend the harness
- Not a marketing site: no animations beyond a slow scroll-fade and one auto-cycling phase trace
- Not a full design-system extraction: tokens live inline in the deck and can be lifted later, but no separate package
- Does not duplicate what's in the `iot-ralph-loop` README — the README is the reference; the deck is the pitch

## 4. Slide map (10 main + collapsible appendix)

| # | Slide | Job | Real anchor |
|---|---|---|---|
| 1 | **Title** | Position as the hardware-IoT realization of Agentic DITC | `ralph_core` + `packs/augury_iot`; tech-chip strip in footer |
| 2 | **The three walls** | Why long-running agents need a state layer | Osmani: finite context, no persistent state, no self-verification |
| 3 | **Built on shoulders** | Map prior art → where each idea lives in the code | Karpathy LLM Wiki, Huntley/Carson Ralph, Anthropic harness/managed-agents, Cursor planner/worker/judge, Osmani patterns, ccunpacked visual lineage |
| 4 | **One real task** | Anchor: this is what the harness runs | Excerpt of `specs/apus-installation-service.yaml` (task block, repos, hil) |
| 5 | **The phase machine** | The loop, real and explicit | `STARTUP → PLAN → WORK → HOST_VALIDATE → BUILD → ARTIFACT_VALIDATE → READ_ONLY_HIL → APPROVAL_WAIT → DEPLOY → POST_DEPLOY_HIL → JUDGE → REPAIR → EVOLVE → DONE` from `AGENTS.md`, driven by `ralph_core/phase_machine.py` |
| 6 | **Four roles, separated** | Worker can't grade itself (Cursor/Anthropic finding) | `ralph_core/roles/{planner,worker,judge,repair}.py` |
| 7 | **Validation is a contract** | No behavior ships without a durable path | `packs/augury_iot/validation_policy.yaml` (3 dispositions + `blocked_validation_gap`) and `risk_map.yaml` (file→risk-class) |
| 8 | **A real verdict** | This actually ran on a board | `state/bench-apus-mp255-port/verdict.json` + `evidence/{build,hil,judge,ssh}/` tree |
| 9 | **Self-evolution: wiki + MCP** | Karpathy's wiki pattern applied to engineering | `ralph_core/tools/evolution.py` (`WikiProposal`, `MCPToolProposal`, `EvolutionProposer`) and the real `state/bench-apus-mp255-port/drafts/wiki-draft.md` |
| 10 | **Composition with Agentic DITC + ask** | Collaboration angle, concrete asks | Two columns: Serge's Agentic DITC (cloud) vs this work (hardware); shared substrate; explicit asks |
| — | **Appendix** (toggle) | Code-deep reference for after the talk | Full `validation_policy.yaml`, full `risk_map.yaml`, full repos block of the spec, `EvolutionProposer` source, full tech-stack with versions, reading list with one-line takeaways |

## 5. Design system (template-grade)

### 5.1 Tokens

```text
--ink:       #0E1116        /* near-black, body text */
--ink-soft:  #4A5161        /* secondary text */
--paper:     #F8F7F4        /* warm off-white background */
--paper-2:   #FFFFFF        /* card / surface */
--rule:      rgba(14,17,22,.10)
--accent:    #1E5BFF        /* electric blue, used sparingly */
--ok:        #0E7C3A
--warn:      #B45A00
--risk:      #B42318
--display:   "Inter Display","Inter",-apple-system,BlinkMacSystemFont,sans-serif
--mono:      "JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,monospace
```

Type scale: 4-px baseline grid; six steps (12 / 14 / 18 / 24 / 36 / 64 px). Display weight 650, tracking -0.04em on h1/h2. Mono used for code, file refs, phase labels, and metadata only.

Optional dark mode via `prefers-color-scheme` — same palette, swapped roles.

### 5.2 Slide archetypes

1. **Cover** — display headline + eyebrow + tech-chip footer
2. **Stat / framing** — one bold quote/number + attribution + breathing room
3. **Concept map** — left column text, right column diagram (used for slide 3)
4. **Code anchor** — large heading + real file/code excerpt with `file:line` chip
5. **Phase ribbon** — horizontal numbered phases with hairline connector
6. **Role grid** — 2×2 monogram tiles with file refs
7. **Side-by-side compare** — two columns, hairline divider
8. **Ask / north star** — single CTA-styled slide

### 5.3 Imagery (Option A — brand SVGs + monograms + numerals + sigils)

- **Tech chips** use real brand SVG logos (Python, Anthropic, Claude, MCP, Cursor, Google Cloud, GitHub) — public marks, single-color
- **Roles** use 56×56 monogram tiles: outlined letter (P / W / J / R) over paper square, file ref below in mono
- **Phases** use display numerals (01–13) — no icons (ccunpacked-style)
- **Risk classes** use 24×24 hand-drawn SVG sigils with one accent stroke each (chip / brick / radio-wave / cloud-link)
- **Inspiration credits** use typographic name + role chip (no portraits unless explicitly added later)
- All glyphs structured so each is one inline SVG with `currentColor` — replaceable in seconds

### 5.4 Motion

- Scroll-triggered fade-in only, 800ms ease-out
- Phase trace is the only auto-cycling element; pauses when off-screen; cycles at 4-second intervals through three real frames (spec → phase log → verdict.json)
- No parallax, no decorative animation

### 5.5 Print mode

- One slide per page, footer with title + slide number
- Appendix flattens into pages 11–14
- Tech chips and SVG sigils render correctly (no background-dependent glyphs)

## 6. Code grounding map

| Slide | File / artifact | Role on slide |
|---|---|---|
| 1 | `pyproject.toml`, `requirements.txt` | Tech-chip footer (real versions) |
| 3 | `packs/augury_iot/wiki_targets.yaml`, `mcp_targets.yaml`, `ralph_core/roles/` | Mapping prior art → code locations |
| 4 | `specs/apus-installation-service.yaml` lines 1–80 | Spec excerpt |
| 5 | `AGENTS.md` line 11; `ralph_core/phase_machine.py` | Phase chain text + module reference |
| 6 | `ralph_core/roles/{planner,worker,judge,repair}.py` | Role file refs |
| 7 | `packs/augury_iot/validation_policy.yaml` lines 1–25 + 38–60; `risk_map.yaml` lines 1–15 | YAML excerpts |
| 8 | `state/bench-apus-mp255-port/verdict.json` (full); `evidence/{build,hil,judge,ssh}/` listing | Real verdict JSON + evidence tree |
| 9 | `ralph_core/tools/evolution.py` lines 17–80; `state/bench-apus-mp255-port/drafts/wiki-draft.md` | Class signatures + draft existence |

## 7. Attribution

Each prior-art credit on slide 3 carries a hyperlink chip:

- **Karpathy — LLM Wiki** → https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- **Huntley — Ralph (the original loop)** → https://ghuntley.com/ralph/
- **Carson — Compound Product** → https://github.com/snarktank/compound-product
- **Anthropic — Effective harnesses** → https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- **Anthropic — Managed Agents** → https://www.anthropic.com/engineering/managed-agents
- **Cursor — Scaling agents** → https://cursor.com/blog/scaling-agents
- **Osmani — Long-running agents** → https://addyosmani.com/blog/long-running-agents/
- **ccunpacked.dev** → https://ccunpacked.dev/ (visual lineage)
- **Serge Krul — Agentic DITC (internal)** → linked on slide 10

## 8. Acceptance criteria

The deck is done when:

1. All 10 main slides render correctly in Chrome and Safari at 1280×800 and 1920×1080
2. Print preview produces a clean PDF at A4 and US Letter, one slide per page, appendix on subsequent pages
3. Every concrete claim cites a real file in `~/Repos/iot-ralph-loop` (no fictional commands, no fictional spec names, no fictional verdict shapes)
4. All eight inspirations from §7 appear with working hyperlinks
5. The tech-chip footer lists the real dependencies from `pyproject.toml` with versions
6. No emoji-as-icon survives in the main flow (appendix may use plain text bullets)
7. The design tokens from §5.1 are defined as CSS custom properties — a future deck can reuse them by lifting the `:root` block and slide archetypes
8. Keyboard navigation (← / →) works; nav bar shows N/10 counter
9. The collapsible appendix opens with a button at the end of slide 10 and is hidden by default

## 9. Out of scope (now)

- Live demo recording or screencast
- Brand kit extraction into a separate file
- Dark mode (token-ready, not implemented)
- Speaker notes
- Multi-language

## 10. Risks

- **Brand SVG availability** — if a vendor mark is unclear (e.g. MCP), I substitute a typographic chip and flag in code comment for replacement
- **Spec timing** — task ID `bench-apus-mp255-port` was a simulation run. The deck should label this honestly ("verdict shown is from a simulation run; real bench evidence collected separately"), not claim a fully-passed live run if the run's notes say `FakeJudge synthetic verdict`. **This is checked against the real `verdict.json` notes.**
- **Audience drift** — if attendees aren't familiar with `apus-installation-service`, slide 4 needs a one-liner so the spec excerpt is legible without the repo open
