# Token cost: direct read vs. knowledge graph

Question: "Which 5 countries have the most Nobel laureates per million inhabitants?"

## Build cost of the graphs (from `graphify-out/cost.json`)

| graph | input tokens | output tokens |
|---|---|---|
| kg-a (countries.xlsx) | 59,128 | 0 |
| kg-b (nobel.xlsx) | 46,853 | 0 |
| **both** | **105,981** | **0** |

Both cost files record 0 output tokens, so the real build cost may be a bit higher than this.

## Cost per question (from `measure.md`)

| method | cost per question | answer (full / partial) |
|---|---|---|
| 9 · direct reads of both Excel files | 8.4k | full* |
| 10 · graph queries (kg-a + kg-b) | 12.3k (+ 106.0k one-time build) | **none**: kg-a has no per-country population nodes |

\* `measure.md` doesn't record whether row 9 answered fully. "Full" is assumed.

**Row 10 gave no answer.** kg-b stores a `laureate_count` for each of its 80 countries. kg-a describes only the workbook's structure (sheets, sources, scripts). Its only population figures are India and Pitcairn Islands, so laureates per million can't be computed from the graphs.

## Break-even

Graph route cost: 105,981 + 12.3k × n. Direct route cost: 8.4k × n.

- **With the measured numbers, there is no break-even.** Each graph question costs 3.9k *more* than a direct read, so the graph route falls further behind with every question and never pays back the 106k build.
- **Hypothetically, if graph queries were nearly free**, the build would pay for itself after 105,981 / 8.4k ≈ 12.6, so from the **13th question** on.
- In general, break-even = build / (direct − graph). It exists only when a graph query is cheaper than a direct read.

Caveat: row 10's 12.3k includes extra work to inspect `graph.json` attributes after the plain `graphify query` output came back truncated and without numbers. That extra work is a real cost of the graph route here, but a better-built graph would need less of it.

## When would I build a graph?

I would build a graph when the source is large, messy, or spread over many files, so that reading it directly per question costs far more than a compact graph query. It pays off only when many questions will be asked against the same, mostly stable data, enough to cover the one-time build cost. For a small, structured pair of spreadsheets and a one-off numeric question like this one, direct reads are cheaper and more reliable. This test also showed that a graph can drop the very values a question needs.
