# Technology Docs Retrieval — deck spec

## Purpose

A 5-minute GenAI Guild talk on rebuilding retrieval for
`augurysys/augury-iot-technology-docs` — 51 vendor doc sets behind an MCP server.

The talk is not about building a RAG index. It is about **instrumenting one that
already existed** against real recorded usage, and what that measurement found:

1. A month-old silent failure — every source-filtered query returned nothing.
2. The local index was the **slowest** of the three ways an agent can answer a
   vendor question.
3. A 2021 embedding model was shaping the corpus around its own limits.
4. One of my own hypotheses, killed by the regression set within an hour.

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
- Include the failure slide. It is the most useful thing in the deck.
- Matryoshka is covered on slide 4 as a shipping-cost lever, not as a novelty.

## Slide map

| # | Title | Job |
|---|---|---|
| 1 | The docs search was the slowest way to answer | Hook with the counter-intuitive measured fact |
| 2 | Three paths, timed | Native vs web vs docs latency from real transcripts; why adoption died |
| 3 | Seven of seven filtered queries returned nothing | The silent failure, cause, before/after |
| 4 | A 2021 encoder was shaping the corpus | Long-context model, late chunking, hybrid+rerank, visual/MaxSim, Matryoshka |
| 5 | Measurement killed my best idea | The reverted hypothesis; the replay harness is the deliverable |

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
