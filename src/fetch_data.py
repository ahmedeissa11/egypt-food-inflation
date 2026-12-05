"""Download the raw inputs (run once; the repo also ships the files in data/raw)."""
import urllib.request

FILES = {
    "data/raw/wfp_food_prices_egy.csv":
        "https://data.humdata.org/dataset/230e991f-3438-4763-8044-e424b5a67bec/resource/"
        "561cea27-29af-40b8-bf3f-633c734cecb2/download/wfp_food_prices_egy.csv",
    "data/raw/wfp_markets_egy.csv":
        "https://data.humdata.org/dataset/230e991f-3438-4763-8044-e424b5a67bec/resource/"
        "e20b5388-eced-4999-875c-a30886fa8428/download/wfp_markets_egy.csv",
    # World Bank WDI, CPI index (2010 = 100), Egypt
    "data/raw/wb_cpi_index_egy.json":
        "https://api.worldbank.org/v2/country/EGY/indicator/FP.CPI.TOTL"
        "?format=json&per_page=100&date=2010:2026",
}

for path, url in FILES.items():
    print("downloading", url)
    urllib.request.urlretrieve(url, path)
    print("  ->", path)
