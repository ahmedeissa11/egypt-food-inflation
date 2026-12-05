"""
Analysis: what got more expensive inside the Egyptian food basket, and what
that does to the cost of a plate.

Every number printed here is written to report/key_figures.json and is the only
source the charts, the PDF report and the LinkedIn post draw from.

Windows
  base      calendar 2021 (12 monthly observations)
  end       calendar 2025 (12 monthly observations)  <- comparable with the
            World Bank annual CPI index, which is an annual average
  latest    Oct 2025 .. Sep 2026 (11 observations: the source file has no
            April 2026 row for any commodity)
"""
import json
import numpy as np
import pandas as pd

PANEL = "data/processed/prices_monthly.csv"
WB = "data/raw/wb_cpi_index_egy.json"
OUT_CHANGES = "data/processed/commodity_changes.csv"
OUT_BASKET = "data/processed/basket_monthly.csv"
OUT_DISHES = "data/processed/dish_monthly.csv"
OUT_CONTRIB = "data/processed/basket_contributions.csv"
OUT_FIG = "report/key_figures.json"

BASE_YEAR = 2021
END_YEAR = 2025
LATEST = ("2025-10", "2026-09")

# Fixed monthly household basket. Quantities are an assumption (documented in
# the README); the point of the index is the price path, not the exact
# consumption level. Units: kg, except eggs (pieces).
BASKET = {
    "Rice": 4.0,
    "Lentils": 1.0,
    "Beans (fava, dry)": 2.0,
    "Wheat flour (unpacked, 72%)": 2.0,
    "Oil (cotton)": 2.0,
    "Tomatoes": 8.0,
    "Meat (chicken, farm)": 4.0,
    "Eggs (medium size)": 30.0,
    "Milk (fresh)": 6.0,
}

# Ingredients per single plate (kg unless stated). Quantities are assumptions.
RECIPES = {
    "Foul medames plate": {
        "Beans (fava, dry)": 0.120,
        "Oil (cotton)": 0.015,
        "Wheat flour (unpacked, 72%)": 0.100,
        "Tomatoes": 0.080,
        "Eggs (medium size)": 1,
    },
    "Koshary plate": {
        "Rice": 0.080,
        "Pasta": 0.070,
        "Lentils": 0.050,
        "Oil (cotton)": 0.015,
        "Tomatoes": 0.100,
    },
    "Chicken and rice plate": {
        "Meat (chicken, farm)": 0.200,
        "Rice": 0.120,
        "Oil (cotton)": 0.020,
        "Tomatoes": 0.080,
    },
}


def months_between(a, b):
    out, y, m = [], int(a[:4]), int(a[5:])
    while True:
        cur = f"{y}-{m:02d}"
        if cur > b:
            break
        out.append(cur)
        m += 1
        if m == 13:
            y, m = y + 1, 1
    return out


panel = pd.read_csv(PANEL)
piv = panel.pivot(index="month", columns="commodity", values="price_egp").sort_index()

base_m = months_between(f"{BASE_YEAR}-01", f"{BASE_YEAR}-12")
end_m = months_between(f"{END_YEAR}-01", f"{END_YEAR}-12")
latest_m = months_between(*LATEST)
window_m = months_between(f"{BASE_YEAR}-01", LATEST[1])

# ---------------------------------------------------------------- headline CPI
wb = json.load(open(WB))[1]
wb = {int(r["date"]): r["value"] for r in wb if r["value"] is not None}
headline = wb[END_YEAR] / wb[BASE_YEAR] - 1

# ------------------------------------------------------- commodity level change
rows = []
for c in piv.columns:
    s = piv[c]
    if s.reindex(window_m).notna().sum() < 60:
        continue
    base = s.reindex(base_m).mean()
    end = s.reindex(end_m).mean()
    latest = s.reindex(latest_m).mean()
    r = s.reindex(window_m).dropna()
    ret = np.log(r).diff().dropna()
    rows.append({
        "commodity": c,
        "category": panel.loc[panel.commodity == c, "category"].iloc[0],
        "unit": panel.loc[panel.commodity == c, "unit"].iloc[0],
        "months_used": int(s.reindex(window_m).notna().sum()),
        "price_2021_egp": round(base, 2),
        "price_2025_egp": round(end, 2),
        "price_latest_egp": round(latest, 2),
        "change_2021_2025_pct": round((end / base - 1) * 100, 1),
        "change_2021_latest_pct": round((latest / base - 1) * 100, 1),
        "cagr_2021_2025_pct": round(((end / base) ** (1 / (END_YEAR - BASE_YEAR)) - 1) * 100, 1),
        "ann_volatility_pct": round(ret.std() * np.sqrt(12) * 100, 1),
    })
chg = pd.DataFrame(rows).sort_values("change_2021_2025_pct", ascending=False)
chg.to_csv(OUT_CHANGES, index=False)

# --------------------------------------------------------------- basket index
basket = pd.DataFrame(index=piv.index)
basket["cost_egp"] = sum(q * piv[c] for c, q in BASKET.items())
basket = basket.loc[window_m]
base_cost = basket.loc[base_m, "cost_egp"].mean()
basket["index"] = basket["cost_egp"] / base_cost * 100
basket["yoy_pct"] = basket["cost_egp"].pct_change(12, fill_method=None) * 100
basket.index.name = "month"
basket.round(2).to_csv(OUT_BASKET)

basket_2025 = basket.loc[end_m, "cost_egp"].mean()
basket_latest = basket.loc[latest_m, "cost_egp"].mean()

# ------------------------------------------------------------ contributions
contrib = []
for c, q in BASKET.items():
    p0, p1 = piv.loc[base_m, c].mean(), piv.loc[end_m, c].mean()
    contrib.append({"commodity": c, "qty_per_month": q,
                    "cost_2021_egp": q * p0, "cost_2025_egp": q * p1,
                    "increase_egp": q * (p1 - p0)})
contrib = pd.DataFrame(contrib)
contrib["share_of_increase_pct"] = contrib["increase_egp"] / contrib["increase_egp"].sum() * 100
contrib = contrib.sort_values("increase_egp", ascending=False)
contrib.round(2).to_csv(OUT_CONTRIB, index=False)

# ------------------------------------------------------------------- dishes
dishes = pd.DataFrame(index=piv.index)
for name, ing in RECIPES.items():
    dishes[name] = sum(q * piv[c] for c, q in ing.items())
dishes = dishes.loc[window_m]
dishes.index.name = "month"
dishes.round(2).to_csv(OUT_DISHES)

dish_stats = {}
for name in RECIPES:
    s = dishes[name]
    b, e, l = s.reindex(base_m).mean(), s.reindex(end_m).mean(), s.reindex(latest_m).mean()
    dish_stats[name] = {
        "cost_2021_egp": round(b, 2),
        "cost_2025_egp": round(e, 2),
        "cost_latest_egp": round(l, 2),
        "change_2021_2025_pct": round((e / b - 1) * 100, 1),
        "change_2021_latest_pct": round((l / b - 1) * 100, 1),
        "last_month_used": s.dropna().index.max(),
    }

# ---------------------------------------------------------------- key figures
top = chg.iloc[0]
bottom = chg.iloc[-1]
figures = {
    "window": {"start": window_m[0], "end": window_m[-1],
               "months_in_window": len(window_m),
               "months_with_data": int(piv.loc[window_m, chg.commodity].notna().any(axis=1).sum()),
               "missing_months": [m for m in window_m
                                  if piv.loc[m, chg.commodity].isna().all()]},
    "commodities_analysed": int(len(chg)),
    "headline_cpi_2021_2025_pct": round(headline * 100, 1),
    "headline_source": "World Bank WDI FP.CPI.TOTL (index 2010=100): "
                       f"{wb[BASE_YEAR]:.2f} ({BASE_YEAR}) -> {wb[END_YEAR]:.2f} ({END_YEAR})",
    "basket": {
        "items": len(BASKET),
        "cost_2021_egp": round(base_cost, 2),
        "cost_2025_egp": round(basket_2025, 2),
        "cost_latest_egp": round(basket_latest, 2),
        "change_2021_2025_pct": round((basket_2025 / base_cost - 1) * 100, 1),
        "change_2021_latest_pct": round((basket_latest / base_cost - 1) * 100, 1),
        "peak_index": round(float(basket["index"].max()), 1),
        "peak_month": basket["index"].idxmax(),
        "latest_index": round(float(basket["index"].dropna().iloc[-1]), 1),
    },
    "fastest_mover": {"commodity": top.commodity,
                      "change_2021_2025_pct": float(top.change_2021_2025_pct),
                      "price_2021_egp": float(top.price_2021_egp),
                      "price_2025_egp": float(top.price_2025_egp),
                      "cagr_pct": float(top.cagr_2021_2025_pct)},
    "slowest_mover": {"commodity": bottom.commodity,
                      "change_2021_2025_pct": float(bottom.change_2021_2025_pct)},
    "median_item_change_pct": round(float(chg.change_2021_2025_pct.median()), 1),
    "items_above_headline": int((chg.change_2021_2025_pct > headline * 100).sum()),
    "top_contributor": {"commodity": contrib.iloc[0].commodity,
                        "share_of_increase_pct": round(float(contrib.iloc[0].share_of_increase_pct), 1)},
    "top3_share_of_increase_pct": round(float(contrib["share_of_increase_pct"].head(3).sum()), 1),
    "real_change_vs_headline_pct": round(((basket_2025 / base_cost) / (1 + headline) - 1) * 100, 1),
    "items_that_doubled": int((chg.change_2021_2025_pct >= 100).sum()),
    "peak_yoy": {"pct": round(float(basket["yoy_pct"].max()), 1),
                 "month": str(basket["yoy_pct"].idxmax())},
    "latest_yoy": {"pct": round(float(basket["yoy_pct"].dropna().iloc[-1]), 1),
                   "month": str(basket["yoy_pct"].dropna().index[-1])},
    "dishes": dish_stats,
    "ranking": chg[["commodity", "change_2021_2025_pct", "change_2021_latest_pct"]].to_dict("records"),
    "volatility_top": chg.sort_values("ann_volatility_pct", ascending=False)
                         [["commodity", "ann_volatility_pct", "change_2021_2025_pct"]]
                         .head(5).to_dict("records"),
}
json.dump(figures, open(OUT_FIG, "w"), indent=2, ensure_ascii=False)

# ---------------------------------------------------------------------- print
print(f"window {window_m[0]}..{window_m[-1]}  commodities={len(chg)}")
print(f"headline CPI {BASE_YEAR}->{END_YEAR}: {headline*100:+.1f}%")
print(f"basket: {base_cost:.0f} -> {basket_2025:.0f} EGP/month "
      f"({(basket_2025/base_cost-1)*100:+.1f}%), latest {basket_latest:.0f} "
      f"({(basket_latest/base_cost-1)*100:+.1f}%)")
print("\ncommodity ranking (2021 -> 2025 avg):")
print(chg[["commodity", "price_2021_egp", "price_2025_egp", "change_2021_2025_pct",
           "change_2021_latest_pct", "ann_volatility_pct"]].to_string(index=False))
print("\nbasket contributions:")
print(contrib[["commodity", "increase_egp", "share_of_increase_pct"]].to_string(index=False))
print("\ndishes:")
for k, v in dish_stats.items():
    print(f"  {k:26s} {v['cost_2021_egp']:7.2f} -> {v['cost_2025_egp']:7.2f} "
          f"({v['change_2021_2025_pct']:+.1f}%) latest {v['cost_latest_egp']:7.2f} "
          f"({v['change_2021_latest_pct']:+.1f}%)")
