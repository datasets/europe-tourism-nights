#!/usr/bin/env python3
"""Nights guests spend in hotels, holiday homes and campsites in 35 European countries, by month, from Eurostat
(table tour_occ_nim).

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
Python standard library only.
"""
import csv, datetime, gzip, io, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
API = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/tour_occ_nim/"
HEAD = "freq,c_resid,unit,nace_r2,geo"
q = lambda who, where: (f"M.{who}.NR.{where}.?format=TSV&startPeriod=2000-01", f"tour_occ_nim-{who.lower()}-{where.lower()}.tsv.gz", HEAD, f"M,{who},NR,{where}")
# all guests, guests who live abroad and guests who live in the country; then all guests by type of place
TABLES = {"all_nights": q("TOTAL", "I551-I553"), "foreign_guests": q("FOR", "I551-I553"), "domestic_guests": q("DOM", "I551-I553"), "hotels": q("TOTAL", "I551"), "holiday_homes": q("TOTAL", "I552"), "campsites": q("TOTAL", "I553")}
# Eurostat code: (our code, name)
GEO = {"EU27_2020": ("EU27", "European Union"), "AL": ("AL", "Albania"), "AT": ("AT", "Austria"), "BE": ("BE", "Belgium"), "BG": ("BG", "Bulgaria"), "CH": ("CH", "Switzerland"), "CY": ("CY", "Cyprus"), "CZ": ("CZ", "Czechia"), "DE": ("DE", "Germany"), "DK": ("DK", "Denmark"), "EE": ("EE", "Estonia"), "EL": ("GR", "Greece"),
       "ES": ("ES", "Spain"), "FI": ("FI", "Finland"), "FR": ("FR", "France"), "HR": ("HR", "Croatia"), "HU": ("HU", "Hungary"), "IE": ("IE", "Ireland"), "IS": ("IS", "Iceland"), "IT": ("IT", "Italy"), "LT": ("LT", "Lithuania"), "LU": ("LU", "Luxembourg"), "LV": ("LV", "Latvia"), "ME": ("ME", "Montenegro"), "MK": ("MK", "North Macedonia"), "MT": ("MT", "Malta"), "NL": ("NL", "Netherlands"), "NO": ("NO", "Norway"), "PL": ("PL", "Poland"),
       "PT": ("PT", "Portugal"), "RO": ("RO", "Romania"), "RS": ("RS", "Serbia"), "SE": ("SE", "Sweden"), "SI": ("SI", "Slovenia"), "SK": ("SK", "Slovakia"), "TR": ("TR", "Turkey")}
LEFT_OUT = {"EU25", "EU27_2007", "EU28", "UK", "LI", "MD", "XK"}   # older make-ups of the EU; the UK stops in 2020; Liechtenstein, Moldova and Kosovo have few figures
live = "--offline" not in sys.argv; V = {}
for t, (path, raw, head, fixed) in TABLES.items():
    f = ROOT / "archive" / raw
    if live:
        for i in range(5):
            try: b = urllib.request.urlopen(urllib.request.Request(API + path, headers={"User-Agent": "DataHub (+https://datahub.io)"}), timeout=180).read(); break
            except OSError:
                if i == 4: raise
                time.sleep(15 * (i + 1))
        b = gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b; assert b.startswith(head.encode()) and b.count(b"\n") > 20, ("not the table", t, b[:200]); f.write_bytes(gzip.compress(b, 9, mtime=0)); time.sleep(2)
    r = csv.reader(io.TextIOWrapper(gzip.open(f), "utf-8"), delimiter="\t"); h = next(r); assert h[0] == head + "\\TIME_PERIOD", h[0]
    for line in r:
        key, geo = line[0].rsplit(",", 1); assert key == fixed and (t, geo) not in V, line[0]; V[t, geo] = {}
        for p, v in zip(h[1:], line[1:]):
            v = v.split()
            if v and v[0] != ":":
                V[t, geo][p.strip()] = float(v[0])
got = {g for t, g in V if t == "all_nights" and V[t, g]}; assert got == set(GEO) | LEFT_OUT, ("countries changed", got ^ (set(GEO) | LEFT_OUT))
num = lambda m: int(m[:4]) * 12 + int(m[5:]); rows = []
def year(s, m):   # total of the 12 months to m, if all are there
    k = [f"{(num(m) - 1 - i) // 12}-{(num(m) - 1 - i) % 12 + 1:02d}" for i in range(12)]
    return sum(s[x] for x in k) if all(x in s for x in k) else None
for g, (code, name) in sorted(GEO.items(), key=lambda t: (t[1][0] != "EU27", t[1][1])):
    X = {t: V.get((t, g), {}) for t in TABLES}; a, f, d = X["all_nights"], X["foreign_guests"], X["domestic_guests"]; k = sorted(a)
    assert all(v == int(v) and 0 <= v < 7e8 for s in X.values() for v in s.values()), ("not whole nights or not plausible", g)
    for m in k:
        if m in f and m in d: assert abs(f[m] + d[m] - a[m]) <= max(50, .02 * a[m]), ("foreign and domestic guests do not add up", g, m, a[m], f[m], d[m])
        if all(m in X[t] for t in ("hotels", "holiday_homes", "campsites")): assert abs(sum(X[t][m] for t in ("hotels", "holiday_homes", "campsites")) - a[m]) <= max(50, .02 * a[m]), ("types of place do not add up", g, m)
    if live: assert (datetime.date.today() - datetime.date.fromisoformat(k[-1] + "-01")).days <= (150 if code == "EU27" else 200 if code in ("DE", "FR", "IT", "ES", "GR", "AT") else 400), ("source has stopped", g, k[-1])
    for m in k:
        ya, yf = year(a, m), year(f, m)
        rows.append({"month": m + "-01", "country_code": code, "country": name, **{t: int(X[t][m]) if m in X[t] else "" for t in TABLES}, "nights_12_months": int(ya) if ya else "", "foreign_share_12_months": f"{100 * yf / ya:.1f}" if ya and yf else ""})
with open(ROOT / "data" / "monthly.csv", "w", newline="") as h: w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(len(rows), "rows,", len(GEO), "areas, to", max(x["month"] for x in rows))
