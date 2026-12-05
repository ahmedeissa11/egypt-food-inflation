"""Charts for the Egypt food inflation project. Output: charts/*.png (200 dpi)."""
import json
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import pandas as pd
from matplotlib.patches import Rectangle

INK = "#1B2A41"
TEAL = "#2A9D8F"
OCHRE = "#E9A23B"
CLAY = "#C1666B"
PLUM = "#6D597A"
GREY = "#8D99AE"
GRID = "#E6E6E6"

mpl.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10.5,
    "axes.edgecolor": "#BFBFBF",
    "axes.labelcolor": INK,
    "axes.titlecolor": INK,
    "xtick.color": "#5A5A5A",
    "ytick.color": "#5A5A5A",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
})

CAT_COLOR = {
    "cereals and tubers": TEAL,
    "milk and dairy": OCHRE,
    "meat, fish and eggs": CLAY,
    "vegetables and fruits": PLUM,
    "oil and fats": "#B08968",
    "pulses and nuts": "#4A7C59",
    "miscellaneous food": GREY,
}

fig_dir = "charts"
figs = json.load(open("report/key_figures.json"))
chg = pd.read_csv("data/processed/commodity_changes.csv")
basket = pd.read_csv("data/processed/basket_monthly.csv", index_col="month")
dishes = pd.read_csv("data/processed/dish_monthly.csv", index_col="month")
contrib = pd.read_csv("data/processed/basket_contributions.csv")
prices = pd.read_csv("data/processed/prices_monthly.csv")

headline = figs["headline_cpi_2021_2025_pct"]


def finish(fig, title, subtitle, source, path):
    fig.text(0.055, 0.965, title, fontsize=15.5, weight="bold", color=INK, va="top")
    fig.text(0.055, 0.905, subtitle, fontsize=10.5, color="#5A5A5A", va="top")
    fig.text(0.055, 0.022, source, fontsize=8, color="#8A8A8A", va="bottom")
    fig.savefig(f"{fig_dir}/{path}", dpi=200, bbox_inches="tight", pad_inches=0.35)
    plt.close(fig)
    print("wrote", path)


SRC_PRICES = ("Prices: WFP / HDX \u201cEgypt \u2013 Food Prices\u201d, retail EGP, monthly averages "
              "(source: CAPMAS, IDSC). Benchmark: World Bank WDI CPI for Egypt.")

# ------------------------------------------------------------------ chart 1
d = chg.sort_values("change_2021_2025_pct")
fig, ax = plt.subplots(figsize=(9.6, 6.4))
colors = [CAT_COLOR.get(c, GREY) for c in d.category]
bars = ax.barh(d.commodity, d.change_2021_2025_pct, color=colors, height=0.68, zorder=3)
for b, v in zip(bars, d.change_2021_2025_pct):
    ax.text(v + 4, b.get_y() + b.get_height() / 2, f"+{v:.0f}%", va="center",
            fontsize=9.5, color=INK, weight="bold")
ax.axvline(headline, color=INK, ls=(0, (4, 3)), lw=1.3, zorder=4)
ax.text(headline + 5, len(d) - 0.35, f"headline CPI  +{headline:.0f}%", fontsize=9.5,
        color=INK, va="top")
ax.set_xlim(0, max(d.change_2021_2025_pct) * 1.16)
ax.xaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
ax.set_xlabel("change in average retail price, 2021 \u2192 2025")
ax.grid(axis="x", color=GRID, zorder=0)
ax.set_axisbelow(True)
ax.tick_params(axis="y", length=0, labelsize=10)
handles = [Rectangle((0, 0), 1, 1, color=c) for c in [TEAL, OCHRE, CLAY, PLUM, "#B08968", "#4A7C59"]]
ax.legend(handles, ["cereals & tubers", "dairy & eggs", "meat & fish", "vegetables",
                    "oils & fats", "pulses"], loc="lower right", frameon=False, fontsize=8.5)
fig.subplots_adjust(top=0.80, bottom=0.14, left=0.24, right=0.97)
finish(fig, "Everything in the basket rose, but not at the same speed",
       "Cumulative price change by item, average of 2021 vs average of 2025 (14 items with a full series)",
       SRC_PRICES, "chart1_commodity_change.png")

# ------------------------------------------------------------------ chart 2
idx = basket["index"].dropna()
fig, ax = plt.subplots(figsize=(9.6, 5.6))
x = pd.to_datetime(idx.index + "-01")
ax.plot(x, idx.values, color=TEAL, lw=2.6, zorder=4)
ax.fill_between(x, 100, idx.values, color=TEAL, alpha=0.13, zorder=2)
ax.axhline(100, color="#B0B0B0", lw=1)
peak_m, peak_v = idx.idxmax(), idx.max()
ax.scatter([pd.to_datetime(peak_m + "-01")], [peak_v], color=CLAY, s=42, zorder=5)
ax.annotate(f"peak {peak_v:.0f}  ({peak_m})", (pd.to_datetime(peak_m + "-01"), peak_v),
            xytext=(-95, 12), textcoords="offset points", fontsize=9.5, color=INK)
last_m, last_v = idx.index[-1], idx.iloc[-1]
ax.annotate(f"{last_v:.0f} in {last_m}", (pd.to_datetime(last_m + "-01"), last_v),
            xytext=(-150, -46), textcoords="offset points", fontsize=9.5, color=INK,
            arrowprops=dict(arrowstyle="-", color="#B0B0B0", lw=0.8))
ax.axhline(100 + headline, color=INK, ls=(0, (4, 3)), lw=1.2, zorder=3)
ax.text(x[3], 100 + headline + 6, f"headline CPI by 2025: +{headline:.0f}%", fontsize=9.5, color=INK)
ax.set_ylabel("index, 2021 average = 100")
ax.grid(axis="y", color=GRID)
ax.set_axisbelow(True)
ax.xaxis.set_major_locator(mpl.dates.YearLocator())
ax.xaxis.set_major_formatter(mpl.dates.DateFormatter("%Y"))
fig.subplots_adjust(top=0.80, bottom=0.16, left=0.10, right=0.97)
finish(fig, "The household basket costs nearly three times what it did in 2021",
       f"Cost of a fixed 9-item monthly basket \u2014 {figs['basket']['cost_2021_egp']:.0f} EGP in 2021 "
       f"to {figs['basket']['cost_2025_egp']:.0f} EGP in 2025, {figs['basket']['cost_latest_egp']:.0f} EGP in the last 12 months",
       SRC_PRICES, "chart2_basket_index.png")

# ------------------------------------------------------------------ chart 3
basket_items = contrib["commodity"].tolist()
piv = prices.pivot(index="month", columns="commodity", values="price_egp").sort_index()
window = [m for m in piv.index if "2021-01" <= m <= "2026-09"]
piv = piv.loc[window]
base = piv.loc[[m for m in window if m.startswith("2021-")]].mean()
order = chg.set_index("commodity").loc[basket_items, "change_2021_2025_pct"].sort_values(ascending=False).index
fig, axes = plt.subplots(3, 3, figsize=(10.4, 7.2), sharex=True, sharey=True)
for ax, c in zip(axes.ravel(), order):
    s = (piv[c] / base[c] * 100).dropna()
    xx = pd.to_datetime(s.index + "-01")
    ax.plot(xx, s.values, color=TEAL, lw=1.9)
    ax.axhline(100, color="#C9C9C9", lw=0.9)
    ax.set_title(c.replace(" (unpacked, 72%)", "").replace(" (medium size)", "")
                 .replace(" (cotton)", "").replace(" (fresh)", "").replace(" (farm)", ""),
                 fontsize=9.5, color=INK, pad=6, loc="left")
    ax.text(0.98, 0.06, f"+{chg.set_index('commodity').loc[c,'change_2021_2025_pct']:.0f}%",
            transform=ax.transAxes, ha="right", fontsize=9, weight="bold", color=CLAY)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    ax.tick_params(labelsize=8)
    ax.xaxis.set_major_locator(mpl.dates.YearLocator(2))
    ax.xaxis.set_major_formatter(mpl.dates.DateFormatter("%Y"))
fig.suptitle("")
fig.subplots_adjust(top=0.80, bottom=0.09, left=0.07, right=0.97, hspace=0.46, wspace=0.18)
finish(fig, "Same direction, different shapes",
       "Price index of each basket item, 2021 average = 100 (percentage in each panel is the 2021\u21922025 change)",
       SRC_PRICES, "chart3_small_multiples.png")

# ------------------------------------------------------------------ chart 4
d = contrib.sort_values("increase_egp")
fig, ax = plt.subplots(figsize=(9.4, 5.2))
cat = chg.set_index("commodity")["category"]
bars = ax.barh(d.commodity, d.increase_egp, color=[CAT_COLOR.get(cat[c], GREY) for c in d.commodity],
               height=0.66, zorder=3)
for b, v, s in zip(bars, d.increase_egp, d.share_of_increase_pct):
    ax.text(v + 5, b.get_y() + b.get_height() / 2, f"{v:.0f} EGP  ({s:.0f}%)", va="center",
            fontsize=9.5, color=INK)
ax.set_xlabel("added monthly cost per item, 2021 \u2192 2025 (EGP)")
ax.set_xlim(0, d.increase_egp.max() * 1.28)
ax.grid(axis="x", color=GRID, zorder=0)
ax.set_axisbelow(True)
ax.tick_params(axis="y", length=0, labelsize=10)
fig.subplots_adjust(top=0.80, bottom=0.16, left=0.22, right=0.97)
finish(fig, "Three items did more than half of the damage",
       f"Where the extra {figs['basket']['cost_2025_egp']-figs['basket']['cost_2021_egp']:.0f} EGP a month came from "
       f"(share of the total increase in brackets)",
       SRC_PRICES, "chart4_contribution.png")

# ------------------------------------------------------------------ chart 5
fig, ax = plt.subplots(figsize=(9.6, 5.6))
styles = {"Foul medames plate": (TEAL, "-"), "Koshary plate": (OCHRE, "-"),
          "Chicken and rice plate": (CLAY, "-")}
for name, (col, ls) in styles.items():
    s = dishes[name].dropna()
    xx = pd.to_datetime(s.index + "-01")
    ax.plot(xx, s.values, color=col, lw=2.4, ls=ls, zorder=4, label=name)
    ax.text(xx[-1], s.values[-1], f"  {s.values[-1]:.0f} EGP", color=col,
            fontsize=9.5, va="center", weight="bold")
ax.set_ylabel("ingredient cost per plate (EGP)")
ax.grid(axis="y", color=GRID)
ax.set_axisbelow(True)
ax.legend(loc="upper left", frameon=False, fontsize=9.5)
ax.set_xlim(pd.to_datetime("2021-01-01"), pd.to_datetime("2027-01-01"))
ax.xaxis.set_major_locator(mpl.dates.YearLocator())
ax.xaxis.set_major_formatter(mpl.dates.DateFormatter("%Y"))
fig.subplots_adjust(top=0.80, bottom=0.16, left=0.10, right=0.97)
finish(fig, "A plate of koshary now costs three times what it did in 2021",
       "Ingredient cost of one plate at retail prices; recipe quantities are assumptions, prices are observed. The koshary line stops in March 2026, where the source stops reporting pasta.",
       SRC_PRICES, "chart5_dish_cost.png")

# ------------------------------------------------------------------ chart 6
d = chg.sort_values("change_2021_2025_pct")
labels = [c.replace(" (medium size)", "").replace(" (cotton)", "").replace(" (fresh)", "")
          .replace(" (farm)", "").replace(" (local, processed, Nesto)", "")
          .replace(" (medium sized)", "").replace(" (unpacked, 72%)", "")
          .replace(" (fava, dry)", "") for c in d.commodity]
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 5.9), sharey=True)
y = range(len(d))
cols = [CAT_COLOR.get(c, GREY) for c in d.category]
ax1.barh(y, d.change_2021_2025_pct, color=cols, height=0.66, zorder=3)
for yy, v in zip(y, d.change_2021_2025_pct):
    ax1.text(v + 4, yy, f"+{v:.0f}%", va="center", fontsize=9, color=INK)
ax1.axvline(headline, color=INK, ls=(0, (4, 3)), lw=1.1, zorder=4)
ax1.set_yticks(list(y))
ax1.set_yticklabels(labels, fontsize=9.5)
ax1.set_xlim(0, 320)
ax1.xaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
ax1.set_xlabel("cumulative price change, 2021 \u2192 2025")
ax1.grid(axis="x", color=GRID, zorder=0)
ax1.set_axisbelow(True)
ax1.tick_params(axis="y", length=0)

ax2.barh(y, d.ann_volatility_pct, color=[GREY if v < 30 else CLAY for v in d.ann_volatility_pct],
         height=0.66, zorder=3)
for yy, v in zip(y, d.ann_volatility_pct):
    ax2.text(v + 1.5, yy, f"{v:.0f}%", va="center", fontsize=9, color=INK)
ax2.set_xlim(0, 125)
ax2.xaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
ax2.set_xlabel("annualised volatility of monthly prices")
ax2.grid(axis="x", color=GRID, zorder=0)
ax2.set_axisbelow(True)
fig.subplots_adjust(top=0.80, bottom=0.14, left=0.20, right=0.97, wspace=0.12)
finish(fig, "The biggest risers are packaged staples, not fresh food",
       "The same 14 items ranked two ways: how far the price travelled, and how violently it moved",
       SRC_PRICES, "chart6_volatility.png")
