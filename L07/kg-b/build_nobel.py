"""Build nobel.xlsx from Wikipedia.

Run: uv run --with pandas --with lxml --with openpyxl --with requests python build_nobel.py
"""
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import unquote

import lxml.html
import pandas as pd
import requests
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

HERE = Path(__file__).resolve().parent
OUT = HERE / "nobel.xlsx"
COUNTRIES = HERE.parent / "kg-a" / "countries.xlsx"
BASE = "https://en.wikipedia.org/wiki/"
P_BYC, P_LIST = "List_of_Nobel_laureates_by_country", "List_of_Nobel_laureates"
UA = {"User-Agent": "nobel-xlsx-course-script/1.0 (educational use; python-requests)"}
RETRIEVED = date.today().isoformat()
FIRST_YEAR = 2000

CATS = ["Physics", "Chemistry", "Physiology or Medicine", "Literature", "Peace", "Economic Sciences"]
CAT_ALIAS = {"Economics": "Economic Sciences", "Medicine": "Physiology or Medicine"}

# Wikipedia spelling -> spelling in ../kg-a/countries.xlsx (Info sheet)
COUNTRY_ALIAS = {
    "Russia/ USSR": "Russia", "Russia/USSR": "Russia", "Russia and Soviet Union": "Russia",
    "China, People's Republic of": "China", "China, Republic of": "Taiwan",
    "Congo, Democratic Republic": "Democratic Republic of the Congo",
    "Czechia": "Czech Republic", "East Timor": "Timor-Leste", "Myanmar (Burma)": "Myanmar",
}


def clean(s):
    s = re.sub(r"\[[^\]]*\]", "", s.replace("\xa0", " "))
    return re.sub(r"\s+", " ", s).strip()


def tokens(name):
    """Name words without initials, lowercase: 'James J. Heckman' -> {'james', 'heckman'}."""
    return {w for w in re.findall(r"[^\W\d_]+", clean(name).lower()) if len(w) > 1}


def fetch(page):
    r = requests.get(BASE + page, headers=UA, timeout=60)
    r.raise_for_status()
    return lxml.html.fromstring(r.content)


def key(a):
    """Stable id for a linked article: last path segment of the href."""
    return unquote(a.get("href", "").split("/wiki/")[-1].split("#")[0]).replace("_", " ")


def main():
    info = set(pd.read_excel(COUNTRIES, sheet_name="Info")["Country"])

    def canon(name):
        return COUNTRY_ALIAS.get(name, name)

    byc = fetch(P_BYC)
    lst = fetch(P_LIST)

    # ---- 1. ByCountry: summary table --------------------------------------
    rows, dropped, nonnum = [], [], []
    for tr in byc.xpath("(//table[contains(@class,'wikitable')])[1]//tr")[1:]:
        tds = tr.xpath("./td|./th")
        if len(tds) < 2 or not clean(tds[0].text_content()):
            continue
        name = canon(clean(tds[0].text_content()))
        raw = clean(tds[1].text_content())
        m = re.fullmatch(r"(\d+)(?:\s*\(\d+\))?", raw)
        n = int(m.group(1)) if m else None
        if n is None:
            nonnum.append(f"{name}: '{raw}'")
        if name not in info:
            dropped.append(f"{name} ({raw})")
            continue
        rows.append({"Country": name, "Laureates": n})
    by_country = pd.DataFrame(rows).astype({"Laureates": "Int64"})

    # ---- per-country sections: (person key, year, category) -> countries ----
    where = {}  # (key, year, cat) -> list of countries (non-birth-only)
    section_unknown = set()
    by_prize = {}  # (year, cat) -> [(name tokens, countries)], fallback for redirect spellings
    for h in byc.xpath("//h3"):
        country = canon(clean(h.text_content()))
        node = h.getparent() if h.getparent().get("class", "").startswith("mw-heading") else h
        node = node.getnext()
        while node is not None and not (node.tag in ("h2", "h3") or "mw-heading" in (node.get("class") or "")):
            for li in node.xpath("descendant-or-self::ol/li"):
                txt = clean(li.text_content())
                m = re.search(r",\s*([A-Za-z ]+?),\s*(\d{4})\s*$", txt)
                links = [a for a in li.xpath(".//a[@href]") if "/wiki/" in a.get("href")]
                if not m or not links:
                    continue
                cat = CAT_ALIAS.get(m.group(1), m.group(1))
                year = int(m.group(2))
                # entries marked * (country of birth only) are kept: the page's
                # summary counts include them too
                if country not in info:
                    section_unknown.add(country)
                k = (key(links[0]), year, cat)
                where.setdefault(k, [])
                if country not in where[k]:
                    where[k].append(country)
                # also index by visible name, for laureates linked under a redirect
                where.setdefault((clean(links[0].text_content()), year, cat), where[k])
                by_prize.setdefault((year, cat), []).append((tokens(links[0].text_content()), where[k]))
            node = node.getnext()

    # ---- 2. Laureates: main table, years >= 2000 ----------------------------
    table = lst.xpath("(//table[contains(@class,'wikitable')])[1]")[0]
    header = [clean(c.text_content()) for c in table.xpath(".//tr[1]/th")]
    col_cat = []
    for h in header[1:]:
        h = re.sub(r"(?<=[a-z])(?=or\b)", " ", h)  # "Physiologyor Medicine"
        col_cat.append(next(c for c in CATS if c.replace(" ", "") == h.replace(" ", "")))
    lau, unmatched, fuzzy = [], [], []
    for tr in table.xpath(".//tr")[1:]:
        cells = tr.xpath("./td|./th")
        ym = re.match(r"\d{4}", clean(cells[0].text_content()))
        if not ym or int(ym.group()) < FIRST_YEAR:
            continue
        year = int(ym.group())
        for cat, td in zip(col_cat, cells[1:]):
            for a in td.xpath(".//a[@href][not(ancestor::sup)]"):
                if "/wiki/" not in a.get("href"):
                    continue
                name = clean(a.text_content())
                countries = where.get((key(a), year, cat)) or where.get((name, year, cat))
                if countries is None:  # same prize, best overlap of name words
                    tk = tokens(name)
                    # one score per person (a person may sit under several countries)
                    score = {}
                    for t, c in by_prize.get((year, cat), []):
                        score[id(c)] = (max(len(tk & t), score.get(id(c), (0,))[0]), c)
                    cands = sorted(score.values(), key=lambda x: x[0], reverse=True)
                    if cands and cands[0][0] > 0 and (len(cands) == 1 or cands[1][0] < cands[0][0]):
                        countries = cands[0][1]
                        fuzzy.append(f"{year} {cat}: {name} -> {', '.join(countries)}")
                if countries is None:
                    unmatched.append(f"{year} {cat}: {name}")
                    countries = [None]
                for c in countries:
                    lau.append({"Name": name, "Year": year, "Category": cat, "Country": c})
    laureates = pd.DataFrame(lau)

    # ---- 3. ByCategory: distinct laureate-prizes per category ---------------
    distinct = laureates.drop_duplicates(["Name", "Year", "Category"])
    cnt = Counter(distinct["Category"])
    by_cat = pd.DataFrame({"Category": CATS, "Count": [cnt.get(c, 0) for c in CATS]})

    # ---- 4. Sources ----------------------------------------------------------
    sources = pd.DataFrame([
        {"Sheet": "ByCountry", "URL": BASE + P_BYC, "Retrieved": RETRIEVED},
        {"Sheet": "Laureates", "URL": BASE + P_LIST, "Retrieved": RETRIEVED},
        {"Sheet": "Laureates", "URL": BASE + P_BYC, "Retrieved": RETRIEVED},
        {"Sheet": "ByCategory", "URL": BASE + P_LIST, "Retrieved": RETRIEVED},
    ])

    sheets = {"ByCountry": (by_country, "tblByCountry"), "Laureates": (laureates, "tblLaureates"),
              "ByCategory": (by_cat, "tblByCategory"), "Sources": (sources, "tblSources")}
    with pd.ExcelWriter(OUT, engine="openpyxl") as xw:
        for s, (df, _) in sheets.items():
            df.to_excel(xw, sheet_name=s, index=False)
    wb = load_workbook(OUT)
    for s, (df, tname) in sheets.items():
        ws = wb[s]
        ref = f"A1:{get_column_letter(df.shape[1])}{len(df) + 1}"
        t = Table(displayName=tname, ref=ref)
        t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
        ws.add_table(t)
        for i, col in enumerate(df.columns, 1):
            w = max([len(str(col))] + [len(str(v)) for v in df[col] if pd.notna(v)])
            ws.column_dimensions[get_column_letter(i)].width = min(w + 2, 70)
        ws.freeze_panes = "A2"
    wb.save(OUT)

    # ---- report --------------------------------------------------------------
    for s, (df, tname) in sheets.items():
        print(f"{s:<11} {len(df):>4} rows  ({tname})")
    print(f"Laureates: {len(distinct)} distinct laureate-prizes {FIRST_YEAR}-{laureates.Year.max()}")
    print("ByCountry dropped (not in countries.xlsx Info):", dropped or "none")
    print("ByCountry non-numeric counts (left blank):", nonnum or "none")
    print("Laureates matched by name words:", *fuzzy, sep="\n  ")
    print("Laureates without a country:", sorted(set(unmatched)) or "none")
    bad = sorted(set(laureates.Country.dropna()) - info)
    print("Laureates countries not in Info:", bad or "none")
    if bad:
        sys.exit(1)


if __name__ == "__main__":
    main()
