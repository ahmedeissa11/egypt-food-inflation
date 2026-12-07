# Egypt's food basket, 2021 to 2026

What got more expensive inside the Egyptian food basket, and what that does to the cost of a plate of food.

Fourteen staples, 68 months of official retail prices, one fixed basket and three fixed recipes.
Every number in this repository comes from the files in `data/raw` through the scripts in `src`.

**Ahmed Mansour** · December 2026

| | |
|---|---|
| Household basket, 2021 → 2025 average | **480 → 1,276 EGP a month, +165.8%** |
| Headline CPI, same window | **+123.1%** |
| Basket in real terms vs headline inflation | **+19.1%** |
| Items that at least doubled | **14 of 14** |
| Fastest riser | **processed cheese, +273.6%** |
| Basket cost, last 12 months | **1,347 EGP a month, +180.6%** |

## The question

Inflation in Egypt is reported as one number, and that number hides the part households feel every
week: the price of food. Two questions:

1. Which items inside the food basket rose fastest between 2021 and 2026?
2. What happened to the cost of a single plate of food when its ingredients are priced at retail?

## What the data shows

- **Food outran general inflation.** The fixed basket went from 480 to 1,276 EGP a month
  (+165.8%) while headline CPI rose 123.1%. In real terms the basket is 19.1% more expensive than
  general inflation alone would explain.
- **The rise is broad, not a handful of outliers.** The median item rose +199.3%, 12 of the 14 items
  beat headline CPI, and all 14 at least doubled.
- **Processed staples led, fresh produce trailed.** Cheese +273.6%, eggs +228.8%, lentils +222.0%,
  pasta +220.1%, rice +215.2%. Tomatoes rose least (+105.5%) but are by far the most volatile series
  in the sample (105.8% annualised monthly volatility against 11% for milk).
- **Three items carry most of the increase.** Chicken adds 28.7% of the extra monthly spend; chicken,
  eggs and milk together take 56.5% of the 796 EGP increase.
- **The plate follows the shelf.** Ingredient cost of a koshary plate went from 3.26 to 9.62 EGP
  (+195.3%), a chicken-and-rice plate from 8.26 to 23.44 EGP (+183.8%), a foul medames plate from
  6.37 to 16.09 EGP (+152.6%).
- **It is easing, slowly.** Basket cost is +9.0% year on year in 2026-09, against a peak of +86.9% in
  2023-02, and sits 10% below its 2026-05 peak. That is still nearly three times the 2021 level.

## Charts

![Cumulative price change by item](charts/chart1_commodity_change.png)

![Household basket index](charts/chart2_basket_index.png)

![Item price paths](charts/chart3_small_multiples.png)

![Contribution to the basket increase](charts/chart4_contribution.png)

![Cost of a plate](charts/chart5_dish_cost.png)

![Change versus volatility](charts/chart6_volatility.png)

## Data

| Source | What it provides | Link |
|---|---|---|
| WFP / HDX — "Egypt – Food Prices" | Monthly retail food prices in EGP, 40 commodities, Aug 2010 – Sep 2026. Compiled from CAPMAS and the cabinet's IDSC price monitoring. File version updated 29 Nov 2026. | [data.humdata.org/dataset/wfp-food-prices-for-egypt](https://data.humdata.org/dataset/wfp-food-prices-for-egypt) |
| World Bank, World Development Indicators | CPI index, Egypt, 2010 = 100. Used for the headline benchmark: 318.94 (2021) → 711.63 (2025). | [api.worldbank.org/v2/country/EGY/indicator/FP.CPI.TOTL](https://api.worldbank.org/v2/country/EGY/indicator/FP.CPI.TOTL) |
| CAPMAS | October 2026 CPI release (5 Nov 2026): overall index 296.1, +0.6% m/m, annual inflation 12.0%, food & beverages +7.5% y/y, prepared meals +13.2% y/y. | [capmas.gov.eg/mediaLanding/news/13557](https://capmas.gov.eg/mediaLanding/news/13557) |
| Central Bank of Egypt | Inflation rates, updated 9 Nov 2026: headline 12.7% y/y, core 13.1% y/y. | [cbe.org.eg/en/economic-research/statistics/inflation-rates](https://www.cbe.org.eg/en/economic-research/statistics/inflation-rates) |
| FAO GIEWS | Egypt country brief, 13 Nov 2026: annual food inflation 7.9% in September 2026, food prices +3.2% m/m. | [fao.org/giews/countrybrief/country.jsp?code=EGY](https://www.fao.org/giews/countrybrief/country.jsp?code=EGY) |

All sources accessed 5 December 2026.

**Coverage.** The analysis window is 2021-01 to 2026-09: 69 months, of which the fourteen analysed
series cover 68 (April 2026 is absent for these items). Series for onions, garlic, potatoes and beef
stop in October 2022 in the source, so they are excluded rather than imputed.

## Method

1. **Clean** (`src/build_dataset.py`). Keep national retail prices. Convert to EGP per kilogram,
   litre or piece (an 800 g oil pack is scaled to per-kg; an 8-pack of cheese is scaled to per-piece).
   The source switches its market label from "National Average" (to Oct 2022) to
   "Cairo (national average)" (from Jan 2021); the two are chained, and the overlap is checked: for
   the six commodities present in both labels the median ratio is 1.000 for rice, pasta, fava beans
   and sugar, so the labels describe the same price level.
2. **Compare** (`src/analyze.py`). Every comparison uses full calendar years on both sides (2021
   average vs 2025 average) so seasonality cancels; the "latest" figure is the trailing twelve months
   to 2026-09. Headline inflation is the ratio of the World Bank CPI index for the same two years.
3. **Basket.** Nine items with fixed monthly quantities (rice 4 kg, lentils 1 kg, fava beans 2 kg,
   wheat flour 2 kg, cooking oil 2 kg, tomatoes 8 kg, chicken 4 kg, 30 eggs, milk 6 kg). The basket
   is a price index, not a spending survey.
4. **Plates.** Three recipes with fixed gram weights per serving: koshary (rice, pasta, lentils, oil,
   tomato), foul medames (fava beans, oil, flour for bread, tomato, one egg), chicken and rice
   (chicken, rice, oil, tomato). Quantities are assumptions held constant; only prices move.
5. **Outputs.** `report/key_figures.json` holds every number quoted in the report and the post, so
   the prose cannot drift from the data.

## Limitations

- Quantities in the basket and the recipes are assumptions, not observed household consumption. The
  index measures a price path, not spending.
- April 2026 is missing for the analysed series.
- Onions, garlic, potatoes and beef stop in October 2022 in the source, so the koshary and chicken
  plates are costed without onion or potato, and beef is not part of the ranking.
- From November 2022 the price series is Cairo-specific rather than national.
- Prices are nominal EGP and are not deflated; the comparison with headline CPI is a ratio of two
  nominal indices over the same window.
- The data measures prices, not causes. No causal claim is made anywhere in this repository.
- Cross-check: the basket's own year-on-year change of +9.0% in 2026-09 sits close to the FAO's
  reported food inflation for Egypt (7.9% in September 2026), which suggests the construction tracks
  the official series reasonably well.

## Run it

```bash
pip install -r requirements.txt
python src/fetch_data.py      # optional: re-download the raw inputs into data/raw
python src/build_dataset.py   # -> data/processed/prices_monthly.csv, coverage.csv
python src/analyze.py         # -> commodity_changes.csv, basket_monthly.csv, dish_monthly.csv,
                              #    basket_contributions.csv, report/key_figures.json
python src/charts.py          # -> charts/*.png
python src/report.py          # -> report/report.html
```

The PDF is printed from `report/report.html` with headless Chrome:

```bash
google-chrome --headless --no-pdf-header-footer \
  --print-to-pdf=report/egypt-food-inflation-report.pdf report/report.html
```

## Repository layout

```
data/raw/           original downloads, untouched
data/processed/     cleaned panel and analysis outputs
src/                fetch, clean, analyse, chart, report scripts
charts/             six charts, 200 dpi PNG
report/             PDF report, HTML source, key_figures.json
post/               LinkedIn drafts (short and long)
```

## License

MIT — see [LICENSE](LICENSE).
