# Graph Report - kg-b  (2026-12-08)

## Corpus Check
- Corpus is ~6,233 words - fits in a single context window. You may not need a graph.

## Summary
- 445 nodes · 1198 edges · 40 communities (29 shown, 11 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 4 edges (avg confidence: 0.7)
- Token cost: 46,853 input · 0 output

## Community Hubs (Navigation)
- US & Economics Laureates
- Literature & Central Europe
- Chemistry Laureates
- ByCountry Sheet & Small Nations
- Peace Prize Laureates
- Japan Laureates
- Medicine Laureates
- UK Laureates
- build_nobel.py Pipeline
- Physics Laureates
- France Laureates
- Germany Laureates
- Israel Laureates
- Canada Laureates
- Russia Laureates
- India & South Africa
- Belarus & Ukraine
- Sweden Laureates
- Australia Laureates
- Dataset Sheets & Sources
- Switzerland Laureates
- Norway Laureates
- Italy Laureates
- Belgium Laureates
- Netherlands Laureates
- Finland Laureates
- AI Nobel Cluster 2024
- South Korea Laureates
- Peru & Spain
- Lebanon
- Cyprus
- DR Congo
- Denmark
- Egypt
- Ghana
- Ireland
- Kenya
- Pakistan
- Philippines
- Yemen

## God Nodes (most connected - your core abstractions)
1. `Laureates Sheet` - 332 edges
2. `United States` - 173 edges
3. `ByCountry Sheet` - 83 edges
4. `Nobel Prize in Physics` - 73 edges
5. `Nobel Prize in Chemistry` - 70 edges
6. `Nobel Prize in Physiology or Medicine` - 67 edges
7. `Nobel Prize in Economic Sciences` - 58 edges
8. `United Kingdom` - 45 edges
9. `Nobel Prize in Peace` - 39 edges
10. `Nobel Prize in Literature` - 28 edges

## Surprising Connections (you probably didn't know these)
- `Nobel Laureates Dataset (nobel.xlsx)` --references--> `ByCountry Sheet`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 19 → community 3_
- `Nobel Laureates Dataset (nobel.xlsx)` --references--> `Laureates Sheet`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 19 → community 5_
- `ByCountry Sheet` --references--> `Australia`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 3 → community 18_
- `ByCountry Sheet` --references--> `Austria`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 3 → community 1_
- `ByCountry Sheet` --references--> `Bangladesh`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 3 → community 4_

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **2024 Physics and Chemistry prizes tied to AI/neural networks and protein design** — graphify_out_converted_nobel_622da880_john_hopfield, graphify_out_converted_nobel_622da880_geoffrey_hinton, graphify_out_converted_nobel_622da880_david_baker, graphify_out_converted_nobel_622da880_demis_hassabis, graphify_out_converted_nobel_622da880_john_m_jumper [INFERRED 0.75]
- **Organizations awarded the Nobel Peace Prize (2000-2026)** — graphify_out_converted_nobel_622da880_united_nations, graphify_out_converted_nobel_622da880_international_atomic_energy_agency, graphify_out_converted_nobel_622da880_grameen_bank, graphify_out_converted_nobel_622da880_intergovernmental_panel_on_climate_change, graphify_out_converted_nobel_622da880_european_union, graphify_out_converted_nobel_622da880_organisation_for_the_prohibition_of_chemical_weapons, graphify_out_converted_nobel_622da880_tunisian_national_dialogue_quartet, graphify_out_converted_nobel_622da880_international_campaign_to_abolish_nuclear_weapons, graphify_out_converted_nobel_622da880_world_food_programme, graphify_out_converted_nobel_622da880_memorial, graphify_out_converted_nobel_622da880_centre_for_civil_liberties, graphify_out_converted_nobel_622da880_nihon_hidankyo [EXTRACTED 1.00]

## Communities (40 total, 11 thin omitted)

### Community 0 - "US & Economics Laureates"
Cohesion: 0.08
Nodes (48): Abhijit Banerjee, Alvin E. Roth, Angus Deaton, Ben Bernanke, Christopher A. Sims, Claudia Goldin, Dale T. Mortensen, Daniel McFadden (+40 more)

### Community 1 - "Literature & Central Europe"
Cohesion: 0.06
Nodes (39): Abdulrazak Gurnah, Anne Carson, Annie Ernaux, Anton Zeilinger, Austria, Avram Hershko, Aziz Sancar, Bob Dylan (+31 more)

### Community 2 - "Chemistry Laureates"
Cohesion: 0.07
Nodes (29): Alan J. Heeger, Alan MacDiarmid, Brian K. Kobilka, Carolyn Bertozzi, David Baker, Eric Betzig, Frances H. Arnold, George Smith (+21 more)

### Community 3 - "ByCountry Sheet & Small Nations"
Cohesion: 0.07
Nodes (28): Algeria, Argentina, Azerbaijan, Brazil, Bulgaria, ByCountry Sheet, Chile, Costa Rica (+20 more)

### Community 4 - "Peace Prize Laureates"
Cohesion: 0.08
Nodes (27): Abiy Ahmed, Al Gore, Bangladesh, Barack Obama, Colombia, Ellen Johnson Sirleaf, Ethiopia, European Union (+19 more)

### Community 5 - "Japan Laureates"
Cohesion: 0.14
Nodes (27): Akira Suzuki, Akira Yoshino, Ei-ichi Negishi, Hideki Shirakawa, Hiroshi Amano, Isamu Akasaki, Japan, Kazuo Ishiguro (+19 more)

### Community 6 - "Medicine Laureates"
Cohesion: 0.08
Nodes (26): Bruce Beutler, Carol W. Greider, Charles M. Rice, Craig Mello, David Julius, Drew Weissman, Fred Ramsdell, Gary Ruvkun (+18 more)

### Community 7 - "UK Laureates"
Cohesion: 0.08
Nodes (25): Anthony James Leggett, Clive Granger, David J. Thouless, David MacMillan, Duncan Haldane, Fraser Stoddart, Greg Winter, John B. Gurdon (+17 more)

### Community 8 - "build_nobel.py Pipeline"
Cohesion: 0.14
Nodes (5): clean(), fetch(), key(), main(), tokens()

### Community 9 - "Physics Laureates"
Cohesion: 0.09
Nodes (22): Adam Riess, Andrea M. Ghez, Arthur Ashkin, Barry Barish, Carl Wieman, David Gross, David J. Wineland, Eric Allin Cornell (+14 more)

### Community 10 - "France Laureates"
Cohesion: 0.10
Nodes (21): Alain Aspect, Albert Fert, Andrew Fire, Emmanuelle Charpentier, France, Françoise Barré-Sinoussi, Gérard Mourou, Henri B. Kagan (+13 more)

### Community 11 - "Germany Laureates"
Cohesion: 0.11
Nodes (20): Benjamin List, Czech Republic, Georg Nagel, Gerhard Ertl, Germany, Harald zur Hausen, Herbert Kroemer, Herta Müller (+12 more)

### Community 12 - "Israel Laureates"
Cohesion: 0.22
Nodes (9): Aaron Ciechanover, Ada Yonath, Arieh Warshel, Dan Shechtman, Daniel Kahneman, Israel, Joel Mokyr, Joshua Angrist (+1 more)

### Community 13 - "Canada Laureates"
Cohesion: 0.22
Nodes (9): Alice Munro, Arthur B. McDonald, Canada, Donna Strickland, Jack W. Szostak, Jim Peebles, Peter Howitt, Ralph M. Steinman (+1 more)

### Community 14 - "Russia Laureates"
Cohesion: 0.25
Nodes (8): Alexei Abrikosov, Alexey Ekimov, Andre Geim, Dmitry Muratov, Konstantin Novoselov, Memorial, Russia, Vitaly Ginzburg

### Community 15 - "India & South Africa"
Cohesion: 0.25
Nodes (8): India, J. M. Coetzee, Kailash Satyarthi, Michael Levitt, Navi Pillay, South Africa, Sydney Brenner, Venkatraman Ramakrishnan

### Community 16 - "Belarus & Ukraine"
Cohesion: 0.33
Nodes (6): Ales Bialiatski, Belarus, Centre for Civil Liberties, Svetlana Alexievich, Ukraine, Zhores Alferov

### Community 17 - "Sweden Laureates"
Cohesion: 0.33
Nodes (6): Anne L'Huillier, Arvid Carlsson, Svante Pääbo, Sweden, Tomas Lindahl, Tomas Tranströmer

### Community 18 - "Australia Laureates"
Cohesion: 0.33
Nodes (6): Australia, Barry Marshall, Brian Schmidt, Elizabeth Blackburn, Richard Robson, Robin Warren

### Community 19 - "Dataset Sheets & Sources"
Cohesion: 0.40
Nodes (5): ByCategory Sheet, Nobel Laureates Dataset (nobel.xlsx), Sources Sheet, Wikipedia: List of Nobel laureates, Wikipedia: List of Nobel laureates by country

### Community 20 - "Switzerland Laureates"
Cohesion: 0.40
Nodes (5): Didier Queloz, Jacques Dubochet, Kurt Wüthrich, Michel Mayor, Switzerland

### Community 21 - "Norway Laureates"
Cohesion: 0.40
Nodes (5): Edvard Moser, Finn E. Kydland, Jon Fosse, May-Britt Moser, Norway

### Community 22 - "Italy Laureates"
Cohesion: 0.50
Nodes (4): Giorgio Parisi, Italy, Mario Capecchi, Riccardo Giacconi

### Community 23 - "Belgium Laureates"
Cohesion: 0.67
Nodes (3): Belgium, Francis Halzen, François Englert

### Community 24 - "Netherlands Laureates"
Cohesion: 0.67
Nodes (3): Ben Feringa, Netherlands, Organisation for the Prohibition of Chemical Weapons

### Community 25 - "Finland Laureates"
Cohesion: 0.67
Nodes (3): Bengt R. Holmström, Finland, Martti Ahtisaari

### Community 26 - "AI Nobel Cluster 2024"
Cohesion: 0.67
Nodes (3): Demis Hassabis, Geoffrey Hinton, John Hopfield

### Community 27 - "South Korea Laureates"
Cohesion: 0.67
Nodes (3): Han Kang, Kim Dae-jung, South Korea

### Community 28 - "Peru & Spain"
Cohesion: 0.67
Nodes (3): Mario Vargas Llosa, Peru, Spain

## Knowledge Gaps
- **25 isolated node(s):** `Argentina`, `Lithuania`, `Mexico`, `Algeria`, `Chile` (+20 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 37 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Laureates Sheet` connect `Japan Laureates` to `US & Economics Laureates`, `Literature & Central Europe`, `Chemistry Laureates`, `ByCountry Sheet & Small Nations`, `Peace Prize Laureates`, `Medicine Laureates`, `UK Laureates`, `Physics Laureates`, `France Laureates`, `Germany Laureates`, `Israel Laureates`, `Canada Laureates`, `Russia Laureates`, `India & South Africa`, `Belarus & Ukraine`, `Sweden Laureates`, `Australia Laureates`, `Dataset Sheets & Sources`, `Switzerland Laureates`, `Norway Laureates`, `Italy Laureates`, `Belgium Laureates`, `Netherlands Laureates`, `Finland Laureates`, `AI Nobel Cluster 2024`, `South Korea Laureates`, `Peru & Spain`, `Lebanon`, `Cyprus`, `DR Congo`, `Denmark`, `Egypt`, `Ghana`, `Ireland`, `Kenya`, `Pakistan`, `Philippines`, `Yemen`?**
  _High betweenness centrality (0.560) - this node is a cross-community bridge._
- **What connects `Argentina`, `Lithuania`, `Mexico` to the rest of the system?**
  _25 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `US & Economics Laureates` be split into smaller, more focused modules?**
  _Cohesion score 0.08156028368794327 - nodes in this community are weakly interconnected._
- **Why does `ByCountry Sheet` connect `ByCountry Sheet & Small Nations` to `US & Economics Laureates`, `Literature & Central Europe`, `Chemistry Laureates`, `Peace Prize Laureates`, `Japan Laureates`, `UK Laureates`, `France Laureates`, `Germany Laureates`, `Israel Laureates`, `Canada Laureates`, `Russia Laureates`, `India & South Africa`, `Belarus & Ukraine`, `Sweden Laureates`, `Australia Laureates`, `Dataset Sheets & Sources`, `Switzerland Laureates`, `Norway Laureates`, `Italy Laureates`, `Belgium Laureates`, `Netherlands Laureates`, `Finland Laureates`, `South Korea Laureates`, `Peru & Spain`, `Lebanon`, `Cyprus`, `DR Congo`, `Denmark`, `Egypt`, `Ghana`, `Ireland`, `Kenya`, `Pakistan`, `Philippines`, `Yemen`?**
  _High betweenness centrality (0.182) - this node is a cross-community bridge._
- **Should `Literature & Central Europe` be split into smaller, more focused modules?**
  _Cohesion score 0.0553306342780027 - nodes in this community are weakly interconnected._
- **Why does `United States` connect `US & Economics Laureates` to `Literature & Central Europe`, `Chemistry Laureates`, `ByCountry Sheet & Small Nations`, `Peace Prize Laureates`, `Japan Laureates`, `Medicine Laureates`, `UK Laureates`, `Physics Laureates`, `France Laureates`, `Germany Laureates`, `Israel Laureates`, `Canada Laureates`, `Russia Laureates`, `India & South Africa`, `Australia Laureates`, `Italy Laureates`, `Belgium Laureates`, `AI Nobel Cluster 2024`, `Lebanon`, `Ireland`, `Philippines`?**
  _High betweenness centrality (0.144) - this node is a cross-community bridge._
- **Should `Chemistry Laureates` be split into smaller, more focused modules?**
  _Cohesion score 0.06896551724137931 - nodes in this community are weakly interconnected._