"""Build the GitHub Page (index.html) from the notebook's exported results.

Run from the project root, after running the notebook:
    python scripts/build_site.py

Reads   site/template.html, data/processed/site_data.json
Writes  index.html
Every number in the page text is computed here from site_data.json, so the page
always matches the notebook.
"""
from pathlib import Path
import json
import re

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def headline_numbers(s: dict) -> dict:
    f1 = lambda v: f"{v:.1f}"
    f2 = lambda v: f"{v:.2f}"
    ca = s["continent_avg"]
    yi = ca["years"].index
    gain = {c: ca[c][yi(2023)] - ca[c][yi(1950)] for c in s["continents"]}
    covid_cont = {c: min(ca[c][yi(2020)], ca[c][yi(2021)]) - ca[c][yi(2019)] for c in s["continents"]}
    af, gap = ca["Africa"], s["gap"]
    log = s["shape"]["Log: life ~ log10 GDP"]
    lin = s["shape"]["Linear: life ~ GDP"]
    cu, ld, lad = s["curve"], s["long_diff"]["stats"], s["ladder"]
    hiv = next(c for c in s["coefs"] if c["term"].startswith("HIV"))
    cl, cv = s["clusters"], s["covid"]
    st = cv["stats"]
    cont_drop = {c: float(np.mean([d for d, k in zip(cv["drop"], cv["continent"]) if k == c])) for c in s["continents"]}
    afb, afa = s["africa_gap"]["before_hiv"], s["africa_gap"]["after_hiv"]
    tw = s["taiwan"]
    ty = tw["years"].index
    return {
        "GAIN_MIN": f1(min(gain.values())), "GAIN_MAX": f1(max(gain.values())),
        "ASIA_1950": f1(ca["Asia"][yi(1950)]), "ASIA_2023": f1(ca["Asia"][yi(2023)]),
        "AF_9000": f1(af[yi(2000)] - af[yi(1990)]), "AF_0019": f1(af[yi(2019)] - af[yi(2000)]),
        "GAP_1950": f1(gap["values"][gap["years"].index(1950)]), "GAP_2023": f1(gap["values"][gap["years"].index(2023)]),
        "COVID_MAX": f1(-min(covid_cont.values())),
        "R2_LOG": f"{log['r2'] * 100:.0f}", "R2_LIN": f"{lin['r2'] * 100:.0f}",
        "CV_LOG": f1(log["cv_rmse"]), "CV_LIN": f1(lin["cv_rmse"]), "SLOPE_2019": f1(log["coefs"]["log_gdp"]),
        "LE5K_FIRST": f1(cu["life_at_5k"][0]), "LE5K_LAST": f1(cu["life_at_5k"][-1]),
        "LE5K_SHIFT": f1(cu["life_at_5k"][-1] - cu["life_at_5k"][0]),
        "SLOPE_FIRST": f1(cu["slope"][0]), "SLOPE_LAST": f1(cu["slope"][-1]),
        "LD_N": ld["countries"], "LD_R": f2(ld["r"]), "LD_LO": f1(ld["slope_lo"]), "LD_HI": f1(ld["slope_hi"]),
        "LD_ZERO": f1(ld["gain_with_zero_growth"]), "LD_POORER": ld["got_poorer_but_lived_longer"],
        "HIV_N": lad["4b. + HIV prevalence"]["n"], "SCHOOL_R": f2(s["school_income_r"]),
        "AF_GAP_BEFORE": f1(-afb), "AF_GAP_AFTER": f1(-afa), "AF_SHARE": f"{(afb - afa) / afb * 100:.0f}",
        "HIV_ABS": f2(-hiv["estimate"]),
        "SIL2": f2(cl["silhouette"]["2"]), "SIL4": f2(cl["silhouette"]["4"]),
        "COVID_SHARE": f"{st['share_with_drop'] * 100:.0f}", "COVID_MEAN": f1(-st["mean_drop"]),
        "COVID_R": f2(st["r_income_drop"]), "COVID_LO": f2(st["r_lo"]), "COVID_HI": f2(st["r_hi"]),
        "SA_DROP": f1(-cont_drop["South America"]), "AF_DROP": f1(-cont_drop["Africa"]),
        "TW_1950": f"{tw['life'][ty(1950)] - tw['expected'][ty(1950)]:.0f}",
        "TW_LE_1950": f1(tw["life"][ty(1950)]), "TW_LE_2023": f1(tw["life"][ty(2023)]),
        "N_COUNTRIES": s["sample"]["countries"], "N_CROSS": s["sample"]["cross_section"],
    }


def main() -> None:
    site = json.loads((ROOT / "data" / "processed" / "site_data.json").read_text(encoding="utf-8"))
    html = (ROOT / "site" / "template.html").read_text(encoding="utf-8")
    for key, value in headline_numbers(site).items():
        html = html.replace("{{" + key + "}}", str(value))
    # embed the data; "</" is escaped so the JSON can never close the <script> tag early
    html = html.replace("{{SITE_DATA}}", json.dumps(site, separators=(",", ":")).replace("</", "<\\/"))
    missing = sorted(set(re.findall(r"\{\{([A-Z0-9_]+)\}\}", html)))
    if missing:
        raise SystemExit(f"unfilled placeholders in template: {missing}")
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    print(f"wrote index.html ({len(html) / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
