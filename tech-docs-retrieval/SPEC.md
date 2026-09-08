# Technology Docs Retrieval — deck spec

## Purpose

A 5-minute GenAI Guild talk on rebuilding retrieval for
`augurysys/augury-iot-technology-docs` — 51 vendor doc sets behind an MCP server.

The talk explains **what technology-docs is, what it solves, and how it works**,
and measures the three ways an agent can get a vendor fact — training memory,
the public web, and this index — against each other on latency and on what
comes back (source, version, citability).

## Audience

R&D engineers at the GenAI Guild weekly. Mixed backend, firmware, platform.
They sat through "tool overload" (Jul 14) and the agentic platform architecture
deep-dive (Aug 11), so they are fluent in retrieval and hostile to hand-waving.
Serge's framing for the last talk was "not the slop u see on LinkedIn" — the bar
is receipts.

Follows Dor Sadeh's Sep 1 firmware talk deliberately: same lane, node/Linux side
instead of EP side, with instrumented numbers rather than anecdotes.

## Constraints

- **5 slides, 5 minutes.** One idea per slide.
- **Every number measured.** No estimates, no illustrative figures. If a number
  is on a slide it came from a command in the appendix.
- Matryoshka is covered on slide 3 as a shipping-cost lever, not as a novelty.
- The before/after latency row stays: it is the honest reason usage was low.

## Slide map

| # | Title | Job |
|---|---|---|
| 1 | Vendor docs the agent can actually cite | What it is, in one line |
| 2 | Firmware decisions turn on vendor facts the model cannot know | The problem; memory vs web vs pinned docs; six shipped decisions |
| 3 | Scrape once, pin the version, search three ways | Architecture: ingest, late chunking, hybrid+rerank, visual/MaxSim, Matryoshka, serving |
| 4 | Three ways to get a vendor fact, measured | Native ~0 s · web 4.25/7.46 s · docs 11.54 s before, 0.47 s now — and what each returns |
| 5 | One skill, two tools, a quoted line | Real output, coverage, gates, how to add a source |

## Code grounding

Everything in the appendix resolves in `~/Repos/augury-iot-technology-docs`:

- `docs_mcp/server.py`, `docs_mcp/retriever.py` — the implied version filter
- `scripts/embeddings/regression.py` + `regression_queries.yaml` — the replay
- `scripts/embeddings/late_chunk.py` — window packing and span pooling
- `docs_mcp/visual.py` — MaxSim, and the -inf padding mask
- `docs_mcp/embeddings.py` — model choice, task prefixes, Matryoshka
- `scripts/check_registry.py` — the `index` gate

## Numbers on the slides, and their source

| Claim | Command |
|---|---|
| 11.54 s / 4.25 s / 7.46 s | transcript scan of `~/.claude/projects` tool durations |
| 7 → 0 zero-result | `regression.py --compare` |
| 41 of 51 sources adrift | `check_registry.py index` |
| 26.75% truncated | corpus sweep of `build_chunk_text` token counts × 1.12 |
| 97,742-char chunk | pre-rebuild `index.pkl` scan |
| smoke 12/12, and 10/12 at cap 300 | `smoke_test.py` |
| 487 datasheet pages | `scripts/visual/fetch_pdfs.py` |

## Design

Augury tokens from `../AUGURY-DESIGN.md`, dark mode toggle included.
5 slides + appendix. Validate with `presentations-deck-validate` before presenting.
