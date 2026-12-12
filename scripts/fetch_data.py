"""Download the raw data from Our World in Data and build one tidy country-year panel.

Run from the project root:
    python scripts/fetch_data.py

Outputs
    data/raw/<dataset>.csv        untouched downloads (kept so the analysis is reproducible offline)
    data/processed/panel.csv      one row per country and year, 1950-2023
"""
from pathlib import Path
import urllib.request

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed"

BASE = "https://ourworldindata.org/grapher/{slug}.csv?v=1&csvType=full&useColumnShortNames=true"

# slug on OWID  ->  (column name in OWID file, our column name)
DATASETS = {
    "life-expectancy": ("life_expectancy_0", "life_exp"),
    "gdp-per-capita-maddison-project-database": ("gdp_per_capita", "gdp_pc"),
    "population": ("population_historical", "population"),
    "share-of-the-population-infected-with-hiv": (
        "hiv_prevalence__age_15_49__sex_total__estimate_central", "hiv_prev"),
    # WHO Global Health Expenditure Database: current health spending as % of GDP
    "total-healthcare-expenditure-gdp": (
        "current_health_expenditure__che__as_percentage_of_gross_domestic_product__gdp__pct",
        "health_share_gdp"),
    # UNDP Human Development Report: mean years of schooling, adults 25+
    "average-years-of-schooling": ("mys__sex_total", "schooling"),
}
CONTINENTS = "continents-according-to-our-world-in-data"


def download(slug: str) -> Path:
    path = RAW / f"{slug}.csv"
    if not path.exists():
        req = urllib.request.Request(BASE.format(slug=slug), headers={"User-Agent": "dscp-eda-fetch"})
        with urllib.request.urlopen(req, timeout=120) as r:
            path.write_bytes(r.read())
        print(f"downloaded {path.name}")
    return path


def countries_only(df: pd.DataFrame) -> pd.DataFrame:
    # OWID files also contain aggregates ("World", "Africa", "High-income countries", ...).
    # Real countries carry a 3-letter ISO code; aggregates have no code or an OWID_ code.
    code = df["code"].fillna("")
    return df[(code.str.len() == 3)]


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)

    frames = []
    for slug, (src_col, col) in DATASETS.items():
        df = countries_only(pd.read_csv(download(slug)))
        df = df[["code", "entity", "year", src_col]].rename(columns={src_col: col})
        frames.append(df[df["year"].between(1950, 2023)])

    panel = frames[0]
    for df in frames[1:]:
        panel = panel.merge(df.drop(columns="entity"), on=["code", "year"], how="left")
    panel = panel.rename(columns={"entity": "country"})

    cont = countries_only(pd.read_csv(download(CONTINENTS)))[["code", "owid_region"]]
    panel = panel.merge(cont.rename(columns={"owid_region": "continent"}), on="code", how="left")

    # Schooling has occasional gaps: fill them by straight-line interpolation
    # inside each country (never extrapolated past the first/last observation).
    panel = panel.sort_values(["code", "year"])
    panel["schooling"] = panel.groupby("code")["schooling"].transform(
        lambda s: s.interpolate(limit_area="inside"))

    cols = ["country", "code", "continent", "year", "life_exp", "gdp_pc", "population",
            "hiv_prev", "health_share_gdp", "schooling"]
    panel = panel[cols].reset_index(drop=True)
    panel.to_csv(OUT / "panel.csv", index=False)
    print(f"wrote {OUT / 'panel.csv'}: {len(panel):,} rows, {panel['code'].nunique()} countries")


if __name__ == "__main__":
    main()
