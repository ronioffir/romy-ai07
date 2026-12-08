# Nobel laureates per million inhabitants: combined answer

**Question:** Which 10 countries have the most Nobel laureates per million inhabitants?

**Status: can't be answered from the two graphs yet.** The kg-a graph has a population figure for only 1 of the 27 countries, so no top 10 can be ranked.

## Sources

| Data | Session | Where it comes from |
|---|---|---|
| Laureate counts | coordinator (kg-b) | `kg-b/graphify-out/graph.json`, the country nodes linked from the ByCountry Sheet node (`laureate_count`), from `nobel.xlsx`, ByCountry sheet (Wikipedia "List of Nobel laureates by country") |
| Populations | kg-a-71 (kg-a) | the kg-a session's own graph (`kg-a/graphify-out/graph.json`), reported by message; the coordinator did not read any kg-a files |

## Table: top 25 countries by laureate count (27 rows, tie at 25th place)

Laureates per million = laureates / (population / 1,000,000)

| Rank | Country | Laureates (kg-b) | Population (kg-a) | Laureates per million |
|---|---|---|---|---|
| 1 | United States | 426 | MISSING | n/a |
| 2 | United Kingdom | 143 | MISSING | n/a |
| 3 | Germany | 116 | MISSING | n/a |
| 4 | France | 78 | MISSING | n/a |
| 5= | Japan | 34 | MISSING | n/a |
| 5= | Sweden | 34 | MISSING | n/a |
| 7= | Russia | 30 | MISSING | n/a |
| 7= | Canada | 30 | MISSING | n/a |
| 9 | Switzerland | 27 | MISSING | n/a |
| 10 | Austria | 25 | MISSING | n/a |
| 11 | Netherlands | 22 | MISSING | n/a |
| 12 | Italy | 21 | MISSING | n/a |
| 13 | Poland | 19 | MISSING | n/a |
| 14 | Hungary | 16 | MISSING | n/a |
| 15 | Australia | 15 | MISSING | n/a |
| 16= | Israel | 14 | MISSING | n/a |
| 16= | Denmark | 14 | MISSING | n/a |
| 16= | Norway | 14 | MISSING | n/a |
| 19 | India | 13 | 1,429,404,000 | **0.0091** |
| 20= | Belgium | 12 | MISSING | n/a |
| 20= | South Africa | 12 | MISSING | n/a |
| 22 | Ireland | 11 | MISSING | n/a |
| 23 | Spain | 8 | MISSING | n/a |
| 24 | Ukraine | 7 | MISSING | n/a |
| 25= | Belarus | 6 | MISSING | n/a |
| 25= | Czech Republic | 6 | MISSING | n/a |
| 25= | Egypt | 6 | MISSING | n/a |

India's population figure comes from kg-a's Population Sheet node, which cites the Wikipedia "List of countries and dependencies by population" (retrieved 2026-12-08). The node gives no as-of date for the figure.

## Top 10 by laureates per million

Not computable. Only one country (India, 0.0091 per million) has both figures.

## Missing data

- **Populations, 26 of 27 missing (kg-a).** The kg-a graph has 30 nodes describing the structure of `countries.xlsx` (its sheets, sources and build script) plus 2 example figures. It has no node for any individual country. kg-a says its source workbook (Population sheet, 239 rows) probably holds the missing values, but they are not in its graph.
- **Taiwan laureate count blank (kg-b).** The ByCountry sheet lists Taiwan with no count, so it can't be ranked and is left out of the top 25.
- **Tie at 25th place.** Belarus, Czech Republic and Egypt each have 6 laureates, so all three are included (27 rows).
- **Graph query truncated.** `/graphify query "Top 25 countries by number of Nobel laureates" --budget 1500` hit its 1500-token budget and stopped before any country counts appeared. The counts were then read from the ByCountry country nodes in the same graph.
