# Graph Report - kg-a  (2026-12-08)

## Corpus Check
- Corpus is ~6,707 words - fits in a single context window. You may not need a graph.

## Summary
- 30 nodes · 45 edges · 8 communities (5 shown, 3 thin omitted)
- Extraction: 82% EXTRACTED · 18% INFERRED · 0% AMBIGUOUS · INFERRED: 8 edges (avg confidence: 0.89)
- Token cost: 59,128 input · 0 output

## Community Hubs (Navigation)
- Country Name Normalization
- HTML Cell Parsing
- Workbook & Table Extraction
- Capitals & Continents Info
- Data Provenance
- Rowspan Grid Expansion
- Area Data

## God Nodes (most connected - your core abstractions)
1. `Info Sheet (Country, Continent, Capital)` - 7 edges
2. `countries.xlsx Workbook` - 6 edges
3. `Population Sheet (Country, Population, Date)` - 6 edges
4. `Area Sheet (Country, Area_km2)` - 5 edges
5. `Sources Sheet (Sheet, URL, Retrieved)` - 5 edges
6. `clean()` - 4 edges
7. `num()` - 4 edges
8. `first_link()` - 3 edges
9. `canon()` - 3 edges
10. `text()` - 2 edges

## Surprising Connections (you probably didn't know these)
- `Area Sheet (Country, Area_km2)` --conceptually_related_to--> `num()`  [INFERRED]
  graphify-out/converted/countries_22812207.md → build_countries.py
- `countries.xlsx Workbook` --conceptually_related_to--> `tables()`  [INFERRED]
  graphify-out/converted/countries_22812207.md → build_countries.py
- `Multiple / De Facto vs De Jure Capitals` --conceptually_related_to--> `first_link()`  [INFERRED]
  graphify-out/converted/countries_22812207.md → build_countries.py
- `Population Sheet (Country, Population, Date)` --conceptually_related_to--> `num()`  [INFERRED]
  graphify-out/converted/countries_22812207.md → build_countries.py
- `Country Name as Join Key` --implements--> `canon()`  [INFERRED]
  graphify-out/converted/countries_22812207.md → build_countries.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Population, Area and Info sheets joined on Country** — graphify_out_converted_countries_22812207_population_sheet, graphify_out_converted_countries_22812207_area_sheet, graphify_out_converted_countries_22812207_info_sheet, graphify_out_converted_countries_22812207_country_key [INFERRED 0.95]
- **Wikipedia source pages for countries.xlsx** — graphify_out_converted_countries_22812207_sources_sheet, graphify_out_converted_countries_22812207_wiki_population_list, graphify_out_converted_countries_22812207_wiki_area_list, graphify_out_converted_countries_22812207_wiki_continent_list, graphify_out_converted_countries_22812207_wiki_capitals_list [EXTRACTED 1.00]

## Communities (8 total, 3 thin omitted)

### Community 1 - "Country Name Normalization"
Cohesion: 0.50
Nodes (4): canon(), num(), Country Name as Join Key, Population Sheet (Country, Population, Date)

### Community 2 - "HTML Cell Parsing"
Cohesion: 0.50
Nodes (4): clean(), first_link(), text(), Multiple / De Facto vs De Jure Capitals

### Community 3 - "Workbook & Table Extraction"
Cohesion: 0.67
Nodes (3): tables(), countries.xlsx Workbook, Disputed / Partially Recognised Territories

### Community 4 - "Capitals & Continents Info"
Cohesion: 0.67
Nodes (3): Info Sheet (Country, Continent, Capital), Transcontinental Entities (multi-continent), Wikipedia: List of national capitals

### Community 5 - "Data Provenance"
Cohesion: 0.67
Nodes (3): Sources Sheet (Sheet, URL, Retrieved), Wikipedia: List of sovereign states and dependent territories by continent, Wikipedia: List of countries and dependencies by population

## Knowledge Gaps
- **2 isolated node(s):** `Transcontinental Entities (multi-continent)`, `Disputed / Partially Recognised Territories`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 10 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `num()` connect `Country Name Normalization` to `Script Imports`, `Area Data`?**
  _High betweenness centrality (0.199) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Info Sheet (Country, Continent, Capital)` (e.g. with `Area Sheet (Country, Area_km2)` and `Population Sheet (Country, Population, Date)`) actually correct?**
  _`Info Sheet (Country, Continent, Capital)` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Transcontinental Entities (multi-continent)`, `Disputed / Partially Recognised Territories` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Info Sheet (Country, Continent, Capital)` connect `Capitals & Continents Info` to `Country Name Normalization`, `HTML Cell Parsing`, `Workbook & Table Extraction`, `Data Provenance`, `Area Data`?**
  _High betweenness centrality (0.197) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Population Sheet (Country, Population, Date)` (e.g. with `num()` and `Area Sheet (Country, Area_km2)`) actually correct?**
  _`Population Sheet (Country, Population, Date)` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Why does `countries.xlsx Workbook` connect `Workbook & Table Extraction` to `Country Name Normalization`, `Capitals & Continents Info`, `Data Provenance`, `Area Data`?**
  _High betweenness centrality (0.170) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Area Sheet (Country, Area_km2)` (e.g. with `num()` and `Info Sheet (Country, Continent, Capital)`) actually correct?**
  _`Area Sheet (Country, Area_km2)` has 3 INFERRED edges - model-reasoned connections that need verification._