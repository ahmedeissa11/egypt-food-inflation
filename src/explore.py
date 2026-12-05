"""Diagnostics: coverage and series-break checks for the WFP Egypt price file."""
import pandas as pd

RAW = "data/raw/wfp_food_prices_egy.csv"

d = pd.read_csv(RAW, parse_dates=["date"])
d = d.sort_values("date")
print(d.groupby("market").agg(n=("price", "size"), first=("date", "min"), last=("date", "max")))

print("\n--- per commodity, per market coverage ---")
for c, g in d.groupby("commodity"):
    parts = []
    for m, gm in g.groupby("market"):
        parts.append(f"{m[:14]}: {len(gm)}m {gm['date'].min().date()}..{gm['date'].max().date()} unit={gm['unit'].iloc[0]}")
    print(f"{c:34s} " + " | ".join(parts))

print("\n--- same-commodity comparison across the two market labels ---")
for c, g in d.groupby("commodity"):
    A = g[g["market"] == "National Average"].drop_duplicates("date").set_index("date")["price"]
    B = g[g["market"] == "Cairo (national average)"].drop_duplicates("date").set_index("date")["price"]
    j = pd.concat([A.rename("a"), B.rename("b")], axis=1).dropna()
    if len(j) >= 3:
        r = (j["b"] / j["a"])
        print(f"{c:34s} overlap {len(j):3d}m ratio mean={r.mean():.3f} median={r.median():.3f} min={r.min():.3f} max={r.max():.3f}")
