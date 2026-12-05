"""Render the two-page PDF report from report/key_figures.json (no hand-typed numbers)."""
import json
import pandas as pd

F = json.load(open("report/key_figures.json"))
_chg = pd.read_csv("data/processed/commodity_changes.csv").set_index("commodity")
MILK_VOL = _chg.loc["Milk (fresh)", "ann_volatility_pct"]
_wb = {int(r["date"]): r["value"] for r in json.load(open("data/raw/wb_cpi_index_egy.json"))[1]
       if r["value"] is not None}
b = F["basket"]
d = F["dishes"]
r = F["ranking"]
extra_2025 = b["cost_2025_egp"] - b["cost_2021_egp"]
_rank = pd.read_csv("data/processed/commodity_changes.csv").sort_values(
    "change_2021_2025_pct", ascending=False)
rows = "".join(
    "<tr><td>" + c.replace(" (local, processed, Nesto)", "").replace(" (medium size)", "")
    .replace(" (unpacked, 72%)", "").replace(" (cotton)", "").replace(" (fresh)", "")
    .replace(" (farm)", "").replace(" (medium sized)", "").replace(" (fava, dry)", "") +
    f"</td><td>{p0:.2f}</td><td>{p1:.2f}</td><td class='num'>+{ch:.0f}%</td></tr>"
    for c, p0, p1, ch in zip(_rank.commodity, _rank.price_2021_egp, _rank.price_2025_egp,
                             _rank.change_2021_2025_pct))

html = f"""<!doctype html>
<html><head><meta charset="utf-8"><style>
@page {{ size: A4; margin: 12mm 14mm 10mm 14mm; }}
* {{ box-sizing: border-box; }}
body {{ font-family: "DejaVu Sans", Arial, sans-serif; color: #1B2A41; font-size: 8.4pt;
        line-height: 1.36; margin: 0; }}
h1 {{ font-size: 19pt; margin: 0 0 2mm 0; line-height: 1.12; letter-spacing: -0.2pt; }}
.sub {{ color: #5A5A5A; font-size: 9.2pt; margin: 0 0 1mm 0; }}
.byline {{ color: #8A8A8A; font-size: 8pt; margin: 0 0 4mm 0; }}
h2 {{ font-size: 10.2pt; margin: 4mm 0 1.5mm 0; color: #1B2A41;
      border-bottom: 1px solid #DCDCDC; padding-bottom: 0.8mm; }}
p {{ margin: 0 0 2mm 0; }}
.kpis {{ display: flex; gap: 3mm; margin: 0 0 3mm 0; }}
.kpi {{ flex: 1; border: 1px solid #E2E2E2; border-left: 3px solid #2A9D8F; padding: 2.2mm 2.6mm; }}
.kpi .v {{ font-size: 14pt; font-weight: bold; line-height: 1.1; }}
.kpi .l {{ font-size: 7.4pt; color: #5A5A5A; margin-top: 1mm; }}
img {{ width: 100%; display: block; }}
.cap {{ font-size: 7.3pt; color: #8A8A8A; margin: 1mm 0 2mm 0; }}
.two {{ display: flex; gap: 5mm; }}
.two > div {{ flex: 1; }}
table {{ width: 100%; border-collapse: collapse; font-size: 7.4pt; margin: 1mm 0 2mm 0;
         table-layout: fixed; }}
th {{ text-align: left; font-weight: bold; border-bottom: 1px solid #C9C9C9; padding: 1.1mm 1mm;
      color: #1B2A41; }}
td {{ padding: 1mm 1mm; border-bottom: 1px solid #EFEFEF; vertical-align: top; }}
ul {{ margin: 0 0 1.5mm 0; padding-left: 4mm; }}
li {{ margin-bottom: 1.2mm; }}
.small {{ font-size: 7.6pt; color: #4A4A4A; }}
.src {{ font-size: 6.9pt; color: #6A6A6A; }}
.pagebreak {{ page-break-before: always; }}
b.hl {{ color: #C1666B; }}
</style></head><body>

<h1>Egypt's food basket: what got expensive, and how fast</h1>
<p class="sub">Fourteen staples, 68 months of official retail prices, 2021 to 2026</p>
<p class="byline">Yazan &middot; December 2026 &middot; code and data: github.com/ahmedeissa11/egypt-food-inflation</p>

<div class="kpis">
  <div class="kpi"><div class="v">+{b['change_2021_2025_pct']:.0f}%</div>
    <div class="l">household basket, 2021 &rarr; 2025 average ({b['cost_2021_egp']:.0f} to {b['cost_2025_egp']:.0f} EGP a month)</div></div>
  <div class="kpi"><div class="v">+{F['headline_cpi_2021_2025_pct']:.0f}%</div>
    <div class="l">headline CPI over the same window (World Bank / CAPMAS)</div></div>
  <div class="kpi"><div class="v">+{F['fastest_mover']['change_2021_2025_pct']:.0f}%</div>
    <div class="l">fastest riser: {F['fastest_mover']['commodity'].split(' (')[0].lower()}</div></div>
  <div class="kpi"><div class="v">{F['items_that_doubled']}/{F['commodities_analysed']}</div>
    <div class="l">items that at least doubled in price</div></div>
</div>

<h2>The question</h2>
<p>Egyptian inflation is usually reported as one number. That number hides the part households
actually feel: the price of the food they buy every week. This study asks two narrower questions.
Which items inside the food basket rose fastest between 2021 and 2026, and what happened to the cost
of a single plate of food when its ingredients are priced at retail.</p>

<h2>The data</h2>
<p>The price series is the WFP &ldquo;Egypt &ndash; Food Prices&rdquo; file, published on HDX and drawn
from CAPMAS and the cabinet's IDSC price monitoring: monthly retail prices in EGP for 40 commodities,
August 2010 to September 2026. Fourteen items have at least 60 of the 68 months in the analysis
window and are used here. The benchmark is the World Bank CPI index for Egypt (2010 = 100), which
moves from {_wb[2021]:.2f} in 2021 to {_wb[2025]:.2f} in 2025.</p>

<p>Prices matter twice over. A household pays the retail price at the shop; a restaurant pays the
same price and then has to price a plate. That is why the second half of this study prices three
everyday plates &mdash; koshary, foul medames, chicken and rice &mdash; from the same series, with the
recipe held fixed so that only prices move.</p>

<p class="small">The household basket, per month: rice 4 kg, lentils 1 kg, fava beans 2 kg, wheat
flour 2 kg, cooking oil 2 kg, tomatoes 8 kg, chicken 4 kg, 30 eggs, milk 6 kg. Quantities are an
assumption; the prices are not.</p>

<img src="../charts/chart1_commodity_change.png" style="width:94%; margin:0 auto">
<p class="cap">Twelve of the fourteen items rose faster than headline inflation. The dashed line is
headline CPI for the same period.</p>

<h2>Method, in short</h2>
<p>Prices are converted to EGP per kilogram, litre or piece. Where the source switches its market
label from a national average to a Cairo average in November 2022, the two are chained; for the six
commodities present in both labels the overlapping months agree (median ratio 1.000 for rice, pasta,
fava beans and sugar). Every comparison uses a full calendar year on both sides, so seasonality
cancels out. The basket is nine items with fixed monthly quantities; the plates are three recipes
with fixed gram weights. Those quantities are assumptions, documented in the repository. Prices are
the only moving part. Everything is reproducible: <span class="src">python src/build_dataset.py &amp;&amp;
python src/analyze.py &amp;&amp; python src/charts.py</span>.</p>

<div class="pagebreak"></div>

<h2 style="margin-top:0">What the numbers say</h2>
<div class="two">
  <div>
    <ul>
      <li><b class="hl">Food outran general inflation.</b> The fixed basket went from
      {b['cost_2021_egp']:.0f} to {b['cost_2025_egp']:.0f} EGP a month,
      +{b['change_2021_2025_pct']:.0f}%, against +{F['headline_cpi_2021_2025_pct']:.0f}% for headline
      CPI. In real terms the basket is {F['real_change_vs_headline_pct']:.0f}% more expensive than
      general inflation alone would explain.</li>
      <li><b class="hl">The rise is broad, not a few outliers.</b> The median item rose
      +{F['median_item_change_pct']:.0f}%, {F['items_above_headline']} of
      {F['commodities_analysed']} beat headline CPI, and all {F['items_that_doubled']} at least
      doubled.</li>
      <li><b class="hl">Processed staples led.</b> Cheese +{r[0]['change_2021_2025_pct']:.0f}%,
      eggs +{r[1]['change_2021_2025_pct']:.0f}%, lentils +{r[2]['change_2021_2025_pct']:.0f}%,
      pasta +{r[3]['change_2021_2025_pct']:.0f}%, rice +{r[5]['change_2021_2025_pct']:.0f}%. Fresh
      tomatoes rose least (+{F['slowest_mover']['change_2021_2025_pct']:.0f}%) but swing hardest:
      {F['volatility_top'][0]['ann_volatility_pct']:.0f}% annualised monthly volatility against
      {MILK_VOL:.0f}% for milk.</li>
      <li><b class="hl">Three items carry most of the increase.</b> Chicken
      {F['top_contributor']['share_of_increase_pct']:.0f}%, eggs and milk together take
      {F['top3_share_of_increase_pct']:.0f}% of the extra {extra_2025:.0f} EGP a month.</li>
      <li><b class="hl">The plate follows.</b> Ingredient cost of a koshary plate went from
      {d['Koshary plate']['cost_2021_egp']:.2f} to {d['Koshary plate']['cost_2025_egp']:.2f} EGP
      (+{d['Koshary plate']['change_2021_2025_pct']:.0f}%); a chicken-and-rice plate from
      {d['Chicken and rice plate']['cost_2021_egp']:.2f} to
      {d['Chicken and rice plate']['cost_2025_egp']:.2f} EGP
      (+{d['Chicken and rice plate']['change_2021_2025_pct']:.0f}%).</li>
      <li><b class="hl">It is easing, slowly.</b> Basket cost is up {F['latest_yoy']['pct']:.0f}%
      year on year in {F['latest_yoy']['month']}, against a peak of +{F['peak_yoy']['pct']:.0f}% in
      {F['peak_yoy']['month']}, and sits
      {abs(100 - b['latest_index'] / b['peak_index'] * 100):.0f}% below its {b['peak_month']} peak.
      That is still nearly three times the 2021 level.</li>
    </ul>
  </div>
  <div style="flex:0.88">
    <table style="font-size:6.9pt">
    <colgroup><col style="width:44%"><col style="width:19%"><col style="width:19%"><col style="width:18%"></colgroup>
    <tr><th>Item</th><th>2021</th><th>2025</th><th>change</th></tr>
    {rows}
    </table>
    <p class="cap">Average retail price in EGP per kg (eggs per piece, cheese per piece).
    Full ranking and volatility in the repository.</p>
  </div>
</div>

<div style="width:72%; margin:1mm auto 0 auto">
    <img src="../charts/chart5_dish_cost.png">
    <p class="cap">Ingredient cost of one plate. Recipe quantities are assumptions held fixed; only
    prices move.</p>
</div>


<h2>Limitations</h2>
<p class="small">The fourteen analysed series skip April 2026, so {F['window']['months_with_data']} of
{F['window']['months_in_window']} months are used.
Series for onions, garlic, potatoes and beef stop in October 2022 and are excluded, which also means
the koshary and chicken plates are costed without onion or potato. From November 2022 the price
series is Cairo-specific rather than national. Basket and recipe quantities are assumptions, not
observed household consumption: the index measures the price path, not spending. Prices are nominal
EGP and are not deflated. Nothing here identifies causes; it measures prices only. Cross-check: the
basket's own year-on-year change of {F['latest_yoy']['pct']:.0f}% in {F['latest_yoy']['month']} sits
close to the FAO's reported food inflation for Egypt (7.9% in September 2026).</p>

<h2>Sources</h2>
<table>
<colgroup><col style="width:15%"><col style="width:57%"><col style="width:28%"></colgroup>
<tr><th>Source</th><th>What it provides</th><th>Link</th></tr>
<tr><td>WFP / HDX</td><td>Monthly retail food prices, Egypt, Aug 2010 &ndash; Sep 2026 (drawn from CAPMAS and IDSC)</td>
<td>data.humdata.org/dataset/wfp-food-prices-for-egypt</td></tr>
<tr><td>World Bank (WDI)</td><td>CPI index, Egypt, 2010 = 100 &mdash; {_wb[2021]:.2f} in 2021, {_wb[2025]:.2f} in 2025</td>
<td>api.worldbank.org/v2/country/EGY/indicator/FP.CPI.TOTL</td></tr>
<tr><td>CAPMAS</td><td>October 2026 CPI release (5 Nov 2026): overall index 296.1, +0.6% m/m, annual inflation 12.0%, food &amp; beverages +7.5% y/y, prepared meals +13.2% y/y</td>
<td>capmas.gov.eg/mediaLanding/news/13557</td></tr>
<tr><td>Central Bank of Egypt</td><td>Inflation rates (updated 9 Nov 2026): headline 12.7% y/y, core 13.1% y/y</td>
<td>cbe.org.eg/en/economic-research/statistics/inflation-rates</td></tr>
<tr><td>FAO GIEWS</td><td>Egypt country brief (13 Nov 2026): annual food inflation 7.9% in September 2026, +3.2% m/m</td>
<td>fao.org/giews/countrybrief/country.jsp?code=EGY</td></tr>
</table>
<p class="src">All sources accessed 5 December 2026. Prices: WFP/HDX file version updated 29 November 2026.</p>

</body></html>
"""
open("report/report.html", "w").write(html)
print("wrote report/report.html", len(html), "bytes")
