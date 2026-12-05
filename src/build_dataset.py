"""
Build the cleaned monthly price panel used by the analysis.

Input : data/raw/wfp_food_prices_egy.csv  (WFP / HDX "Egypt - Food Prices", retail, EGP)
Output: data/processed/prices_monthly.csv (one row per commodity-month, EGP per base unit)
        data/processed/coverage.csv        (per-commodity coverage and splice notes)

Two market labels appear in the source file:
  "National Average"         2010-08 .. 2022-10
  "Cairo (national average)" 2021-01 .. 2026-09
For the six commodities present in both labels the overlapping months agree
(median ratio 1.000 for fava beans, pasta, rice, sugar and lentils), so the
two labels are chained: National Average first, Cairo afterwards.
"""
import json
import pandas as pd

RAW = "data/raw/wfp_food_prices_egy.csv"
OUT = "data/processed/prices_monthly.csv"
COV = "data/processed/coverage.csv"

# unit -> multiplier that turns the quoted price into EGP per kilogram / litre / piece
UNIT_FACTOR = {
    "KG": 1.0,
    "800 G": 1.25,      # a 800 g pack price -> price per kg
    "L": 1.0,
    "Unit": 1.0,        # one egg
    "1 piece": 1.0,
    "8 pcs": 1.0,       # kept per piece; divided below
}

d = pd.read_csv(RAW, parse_dates=["date"])
d = d.sort_values(["commodity", "date"])

rows, coverage = [], []
for commodity, g in d.groupby("commodity"):
    nat = g[g["market"] == "National Average"].drop_duplicates("date")
    cai = g[g["market"] == "Cairo (national average)"].drop_duplicates("date")

    if len(nat) and len(cai):
        # chain: National Average up to its last month, Cairo after it
        cut = nat["date"].max()
        s = pd.concat([nat[nat["date"] <= cut], cai[cai["date"] > cut]])
        note = f"chained at {cut.date()}"
    elif len(nat):
        s = nat
        note = "national average only"
    else:
        s = cai
        note = "cairo label only"

    unit = s["unit"].iloc[0]
    per = {"KG": "kg", "800 G": "kg", "L": "litre", "Unit": "piece",
           "1 piece": "piece", "8 pcs": "piece"}[unit]
    price = s["price"].astype(float)
    if unit == "8 pcs":
        price = price / 8.0
    else:
        price = price * UNIT_FACTOR[unit]

    out = pd.DataFrame({
        "commodity": commodity,
        "date": s["date"].values,
        "price_egp": price.values,
        "unit": per,
        "category": s["category"].values,
        "source_market": s["market"].values,
    })
    rows.append(out)
    coverage.append({
        "commodity": commodity,
        "category": s["category"].iloc[0],
        "unit": per,
        "first_month": s["date"].min().strftime("%Y-%m"),
        "last_month": s["date"].max().strftime("%Y-%m"),
        "months": len(s),
        "splice": note,
    })

panel = pd.concat(rows, ignore_index=True)
panel["month"] = panel["date"].dt.strftime("%Y-%m")
panel = panel[["commodity", "category", "unit", "month", "price_egp", "source_market"]]
panel = panel.drop_duplicates(["commodity", "month"]).sort_values(["commodity", "month"])
panel.to_csv(OUT, index=False)

cov = pd.DataFrame(coverage).sort_values("commodity")
cov.to_csv(COV, index=False)

# commodities that cover the full analysis window 2021-01 .. 2026-09 without gaps
piv = panel.pivot(index="month", columns="commodity", values="price_egp")
window = [f"{y}-{m:02d}" for y in range(2021, 2027) for m in range(1, 13)]
window = [m for m in window if m <= "2026-09"]
full = [c for c in piv.columns if piv.loc[window, c].notna().all()]
print(f"rows={len(panel)} commodities={panel.commodity.nunique()} months={panel.month.nunique()}")
print(f"full-coverage commodities 2021-01..2026-09 ({len(full)}):")
for c in full:
    print("   ", c)
json.dump(full, open("data/processed/full_coverage.json", "w"), indent=2)
