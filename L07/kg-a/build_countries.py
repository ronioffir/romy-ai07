import lxml.html, re, sys, json
from datetime import date, datetime
D, OUT = sys.argv[1], sys.argv[2]
BASE = "https://en.wikipedia.org/wiki/"
P_POP, P_AREA = "List_of_countries_and_dependencies_by_population", "List_of_countries_and_dependencies_by_area"
P_CONT, P_CAP = "List_of_sovereign_states_and_dependent_territories_by_continent", "List_of_national_capitals"
RETRIEVED = sys.argv[3]

def clean(s):
    s = re.sub(r"\[[^\]]*\]", "", s)
    return re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip()
def text(td):
    td = lxml.html.fromstring(lxml.html.tostring(td))
    for x in td.xpath(".//sup|.//span[contains(@style,'display:none')]"): x.drop_tree()
    return clean(td.text_content())
def first_link(td):
    for a in td.xpath(".//a[@rel='mw:WikiLink']"):
        if not a.get("href", "").startswith("#") and clean(a.text_content()):
            return clean(a.text_content())
    return None
def num(s):
    m = re.match(r"^\s*([\d,]+(?:\.\d+)?)\b", s)
    return float(m.group(1).replace(",", "")) if m else None
def grid(table):
    """Expand rowspan/colspan into a list of rows of td/th elements."""
    rows, carry = [], {}
    for tr in table.xpath("./tbody/tr|./tr"):
        row, cells, c = [], list(tr.xpath("./td|./th")), 0
        while cells or c in carry:
            if c in carry:
                el, n = carry[c]; row.append(el)
                if n > 1: carry[c] = (el, n - 1)
                else: del carry[c]
            else:
                el = cells.pop(0)
                for _ in range(int(el.get("colspan", "1") or 1)):
                    row.append(el)
                    rs = int(el.get("rowspan", "1") or 1)
                    if rs > 1: carry[len(row) - 1] = (el, rs - 1)
            c = len(row)
        rows.append(row)
    return rows
def tables(page):
    return lxml.html.parse(f"{D}/{page}.html").getroot().xpath("//table[contains(@class,'wikitable')]")

SOV = r"France|US|UK|France|China|Netherlands|Denmark|Australia|New Zealand|Norway|Finland|disputed"
def canon(n):
    n = re.sub(rf"\s*\((?:{SOV})\)$", "", n).strip()
    return ALIAS.get(n, n)
ALIAS = {  # other pages' spelling -> population-page spelling
    "The Bahamas": "Bahamas", "Bahamas, The": "Bahamas", "The Gambia": "Gambia", "Gambia, The": "Gambia",
    "East Timor": "Timor-Leste", "Federated States of Micronesia": "Micronesia",
    "Congo, Democratic Republic of the": "Democratic Republic of the Congo",
    "Congo, Republic of the": "Republic of the Congo", "Côte d'Ivoire": "Ivory Coast",
    "State of Palestine": "Palestine", "Vatican City State": "Vatican City", "Holy See": "Vatican City",
    "Macao": "Macau", "Cabo Verde": "Cape Verde", "Czechia": "Czech Republic",
    "Republic of China": "Taiwan", "People's Republic of China": "China",
    "Sahrawi Arab Democratic Republic": "Western Sahara", "United States Virgin Islands": "U.S. Virgin Islands",
    "Pitcairn": "Pitcairn Islands", "Korea, North": "North Korea", "Korea, South": "South Korea",
    "Falklands": "Falkland Islands", "Guernsey, Bailiwick of": "Guernsey",
    "French Southern Territories": "French Southern and Antarctic Lands", "Åland Islands": "Åland", "Sao Tome and Principe": "São Tomé and Príncipe",
}

# ---- Population
pop = []
for row in grid(tables(P_POP)[0])[1:]:
    if len(row) < 4 or row[0].tag != "td": continue
    name = canon(text(row[0]))
    if name == "World": continue
    p = num(text(row[1]))
    dt = None
    for sv in row[3].xpath(".//span[@data-sort-value]/@data-sort-value"):
        m = re.search(r"(\d{4})-(\d{2})-(\d{2})", sv)
        if m: dt = date(*map(int, m.groups())); break
    pop.append([name, int(p) if p is not None else None, dt])
popnames = {r[0] for r in pop}

# ---- Continent (main continent tables; Antarctica section lists claims/subantarctic islands, kept as its own continent)
cont = {}
for t in tables(P_CONT):
    h = clean(t.xpath("preceding::h2[1]")[0].text_content())
    for row in grid(t):
        if not row or row[0].tag != "td": continue
        txt = text(row[0])
        if txt.startswith("↓") or txt.startswith("UN member states") or ("See " in txt and "listing" in txt): continue
        n = first_link(row[0])
        if not n or n == "UN member states": continue
        n = canon(n)
        cont.setdefault(n, [])
        if h not in cont[n]: cont[n].append(h)

# ---- Capitals
caps = {}
g = grid(tables(P_CAP)[0])
for row in g[1:]:
    if len(row) < 2 or row[0].tag != "td": continue
    city = first_link(row[0]) or text(row[0])
    note = text(row[0])[len(city):].strip()
    n = first_link(row[1]) or text(row[1])
    n = canon(re.sub(r"\s*\(.*\)$", "", n) if n not in popnames else n)
    lab = f"{city} {note}".strip()
    # capitals page lists these by a part of the territory or a short name; link targets confirm the entity
    if n == "Congo" and row[1].xpath(".//a[@title='Republic of the Congo']"): n = "Republic of the Congo"
    elif n in ("Saint Helena", "Ascension Island", "Tristan da Cunha"):
        lab = f"{city} ({n})"; n = "Saint Helena, Ascension and Tristan da Cunha"
    elif n == "Svalbard and Jan Mayen": n = "Svalbard"
    elif n == "European Union": continue
    caps.setdefault(n, [])
    if lab not in caps[n]: caps[n].append(lab)

# ---- Area: keep ranked rows plus unranked rows that are countries/territories on the other lists
area, dropped = [], []
known = popnames | set(cont) | set(caps)
for row in grid(tables(P_AREA)[0])[1:]:
    if len(row) < 3 or row[0].tag != "td": continue
    rank, raw = text(row[0]), text(row[1])
    n = canon(raw)
    if rank in ("–", "-", "") and n not in known:
        dropped.append(raw); continue
    a = num(text(row[2]))
    area.append([n, a if a is None or a % 1 else int(a)])

# ---- Info: every entity listed on the continent page
info = [[n, " / ".join(c for c in cs if c != "Antarctica") or "Antarctica", "; ".join(caps.get(n, [])) or None]
        for n, cs in sorted(cont.items())]

report = dict(
    pop_not_in_info=sorted(popnames - set(cont)),
    area_not_in_pop=sorted({r[0] for r in area} - popnames),
    info_not_in_pop=sorted(set(cont) - popnames),
    caps_unmatched=sorted(set(caps) - set(cont)),
    info_no_capital=[r[0] for r in info if not r[2]],
    area_dropped=dropped, area_missing=[r[0] for r in area if r[1] is None],
)
json.dump(dict(pop=pop, area=area, info=info), open(OUT, "w"), default=str, ensure_ascii=False)
for k, v in report.items(): print(k, len(v), v)

# ---- Excel
from openpyxl import Workbook
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter
wb = Workbook(); wb.remove(wb.active)
srcs = [["Population", BASE + P_POP], ["Area", BASE + P_AREA], ["Info", BASE + P_CONT], ["Info", BASE + P_CAP]]
sheets = [
    ("Population", "tblPopulation", ["Country", "Population", "Date"], pop, {2: "#,##0", 3: "yyyy-mm-dd"}),
    ("Area", "tblArea", ["Country", "Area_km2"], area, {2: "#,##0.##"}),
    ("Info", "tblInfo", ["Country", "Continent", "Capital"], info, {}),
    ("Sources", "tblSources", ["Sheet", "URL", "Retrieved"], [s_ + [datetime.strptime(RETRIEVED, "%Y-%m-%d").date()] for s_ in srcs], {3: "yyyy-mm-dd"}),
]
for title, tname, hdr, rows, fmts in sheets:
    ws = wb.create_sheet(title); ws.append(hdr)
    for r in rows: ws.append(r)
    for col, f in fmts.items():
        for c in ws.iter_cols(min_col=col, max_col=col, min_row=2):
            for cell in c: cell.number_format = f
    ref = f"A1:{get_column_letter(len(hdr))}{ws.max_row}"
    t = Table(displayName=tname, ref=ref)
    t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(t)
    for i, h in enumerate(hdr, 1):
        w = max(len(str(ws.cell(r, i).value or "")) for r in range(1, ws.max_row + 1))
        ws.column_dimensions[get_column_letter(i)].width = min(max(w, len(h)) + 2, 70)
    ws.freeze_panes = "A2"
wb.save(sys.argv[4])
