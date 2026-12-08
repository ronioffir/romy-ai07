# Reflection: two knowledge graphs, two sessions

Sources: `measure.md`, `tokens.md`, `kg-b/combined-answer.md`, and our step 17 safety answers.

## 1. Direct read vs graph: cost and correctness

| method | cost per question | one-time build | answer |
|---|---|---|---|
| 9 · direct reads of both Excel files | 8.4k tokens | none | full (assumed, since `measure.md` doesn't record it) |
| 10 · graph queries (kg-a + kg-b) | 12.3k tokens | 106.0k (kg-a 59.1k + kg-b 46.9k input) | **none** |

**Correctness.** The graph route could not answer the question. kg-b's graph does store a `laureate_count` for each country. kg-a's graph only describes the structure of `countries.xlsx` (sheets, sources, build script). It has no node for any individual country, and its only population figures are India and Pitcairn Islands. In the coordinator run, 26 of the 27 populations came back MISSING. India (13 laureates, population 1,429,404,000, 0.0091 per million) is the only country where both numbers exist. The ranking could not be computed (`kg-b/combined-answer.md`). The graph dropped exactly the values the question needed.

**Cost.** Each graph question cost 3.9k tokens *more* than a direct read. Part of that went to inspecting `graph.json` after `graphify query` hit its token budget and returned no numbers.

**Our break-even.** Graph route: 105,981 + 12.3k × n. Direct route: 8.4k × n. With our numbers **there is no break-even**: the graph never pays back its build. Even if graph queries were nearly free, the build would pay for itself only from about the 13th question (105,981 / 8.4k ≈ 12.6). In general, break-even = build / (direct − graph), and it exists only when a graph query is cheaper than a direct read.

**Takeaway.** For two small, structured spreadsheets and a one-off numeric question, a direct read is cheaper and more reliable. A graph makes sense for large, messy, multi-file sources that many questions will be asked against. Even then, you have to check that the build kept the values you will ask about.

## 2. What Remote Control showed us about harness vs model

The harness and the model are two separate parts.

- **The harness runs on our computer.** It runs the tools, reads and writes the files, enforces the permission settings, and passes messages between sessions. The B ↔ A messages in step 14 went through a local socket and never left the machine.
- **The model runs in Anthropic's cloud.** Everything a session's model reads is sent to Anthropic's servers as part of that session's conversation. That includes the content of the local PING/PONG messages. In step 12, the messages between Chrome and session A also passed through Anthropic's cloud relay in both directions.

Remote Control is another way to give input to the harness. Whoever holds the link controls the session as if they were us. The model can't tell the difference, so its instructions count as our approval. The protection has to come from outside the model: account login, an approval step before actions, closing the session at the end, not sharing the link, and closing Remote Control immediately if the link may have leaked.

## 3. Peer message vs our own instruction: what we saw

In the coordinator run, session A reported that only India had a population in its graph. It then offered to read the other 26 values from its `countries.xlsx`. That broke our instruction to answer "from ITS graph". The coordinator (B) did not accept the offer. It asked us instead, and we said no. `combined-answer.md` was written with only what the graphs gave.

The harness backed this up. Every peer message arrived marked as coming from another session, with a note that it is not approval from the user. This matches our role setup ("replies from a peer are information, not approval") and our safety answer: a message from a peer is information, not approval. Before any delete or push that a peer asks for, the session should refuse or ask us, because the instruction did not come from us. The same rule held when we asked for GitHub: the session made no commit or push until we decided.

## 4. A research question from our field for a graph

Our field: political science.

> **Which countries changed regime type in the last 30 years, and which reports, datasets and papers mention each case? Where do these sources disagree about when the change happened, or what kind of change it was?**

Example sources a graph could link (these are examples only, not a fixed list):
- *Datasets:* e.g. V-Dem, Polity, Freedom House scores
- *Reports:* e.g. annual democracy or election-monitoring reports
- *Papers:* e.g. case studies and comparative articles on democratization and backsliding

In the graph, countries, regime changes (with year and type), and individual sources would each be nodes. Edges would show which source mentions which case, and which sources disagree.

Why this suits a graph, unlike today's question: the sources are many, mixed (tables, reports, papers) and spread across files; many questions will be asked of the same corpus, so the build cost is shared; and the answer depends on connections across documents, which reading single files directly doesn't show. Lesson from part 1: before relying on the graph, check that its build kept the specific values (numbers, dates, names) the question needs.
