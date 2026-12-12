# Does Money Buy a Longer Life?

**Wealth and life expectancy in 160 countries, 1950–2023.** An exploratory data analysis for the DSCP final project (EDA track), NTNU.

Author: Rackhel (91599044X)

- **Website (GitHub Page):** [`index.html`](index.html), an interactive story with an animated income-vs-life chart
- **Notebook:** [`DSCP_Final_Project_EDA.ipynb`](DSCP_Final_Project_EDA.ipynb), with all code and outputs ([HTML version](notebook.html))
- **Short write-up:** [`writeup.md`](writeup.md)

## Key findings

1. **Income predicts where a country stands.** On a log scale, income alone explains 73% of the differences in life expectancy between countries (2019). Each 10× rise in income goes with about 13.6 more years, a clear case of diminishing returns.
2. **But the whole curve has risen.** At a fixed income of $5,000, expected life rose from 54.2 years (1950) to 68.5 (2022). The same money buys 14.3 more years than it used to.
3. **Getting richer barely predicts living longer.** Within countries, income growth from 1960 to 2019 is only weakly related to years gained (r = 0.15). Countries with zero growth still gained about 18 years.
4. **HIV is what income misses.** African countries live 6.8 years less than income, schooling and health spending predict; adding HIV prevalence shrinks that gap to 3.8 years.
5. **Four typical paths:** early leaders, fast catch-up, slower climb (with an HIV dip in southern Africa) and late starters (k-means clustering).
6. **COVID-19: money did not protect.** Richer countries lost slightly *more* years in 2020–21 (r = −0.18), not fewer.

## Method

```mermaid
flowchart TD
    A[Fetch 7 datasets from Our World in Data] --> B[Merge into one country-year table]
    B --> C[Clean & check, keep countries with at least 1M people, cross-check vs Gapminder]
    C --> D[Transform: log10 GDP, group by continent/year, trajectories]
    D --> Q1[Q1 Trend: group means]
    D --> Q2[Q2 Shape: linear vs log vs log² + cross-validation]
    D --> Q3[Q3 Curve over time: yearly fits + bootstrap]
    D --> Q4[Q4 Within countries: long differences]
    D --> Q5[Q5 Beyond income: multiple regression + residuals]
    D --> Q6[Q6 Trajectories: k-means + silhouette]
    D --> CV[Stress test: COVID-19]
    Q1 & Q2 & Q3 & Q4 & Q5 & Q6 & CV --> E[Export site_data.json]
    E --> F[GitHub Page + notebook]
```

Algorithms: group-by aggregation, ordinary least squares, k-fold cross-validation, bootstrap confidence intervals, long differences, residual analysis, k-means clustering with silhouette scores. The pseudocode is in section 2 of the notebook.

## Repository structure

```text
├── DSCP_Final_Project_EDA.ipynb   # the analysis (code, charts, findings)
├── notebook.html                  # the notebook exported to HTML
├── index.html                     # the GitHub Page (built by scripts/build_site.py)
├── writeup.md                     # short project write-up
├── data/
│   ├── raw/                       # untouched downloads from Our World in Data
│   ├── processed/panel.csv        # merged country-year table, 1950–2023
│   ├── processed/site_data.json   # results exported by the notebook for the website
│   └── gapminder.csv              # original Gapminder sample (used as a cross-check)
├── scripts/
│   ├── fetch_data.py              # download + merge the data
│   ├── build_site.py              # build index.html from site_data.json
│   └── make_flowchart.py          # draw images/flowchart.png
├── site/template.html             # page template for the website
├── images/flowchart.png
└── requirements.txt
```

## Reproduce

```bash
pip install -r requirements.txt
python scripts/fetch_data.py            # only needed to re-download; data/raw is included
jupyter nbconvert --to notebook --execute --inplace DSCP_Final_Project_EDA.ipynb
python scripts/build_site.py            # rebuilds index.html from the notebook's results
jupyter nbconvert --to html DSCP_Final_Project_EDA.ipynb --output notebook
```

All random steps use fixed seeds, so every number reproduces exactly.

**GitHub Pages:** in the repository's *Settings → Pages*, choose *Deploy from a branch*, branch `main`, folder `/ (root)`.

## Data sources

All accessed through [Our World in Data](https://ourworldindata.org):

| Variable | Original source |
| --- | --- |
| Life expectancy at birth | UN World Population Prospects 2024 |
| GDP per person (2011 international $) | Maddison Project Database 2023 |
| Population | UN WPP / HYDE / Gapminder |
| HIV prevalence, adults 15–49 | UNAIDS |
| Health spending, % of GDP | WHO Global Health Expenditure Database |
| Mean years of schooling | UNDP Human Development Report |

Reference: Preston, S. H. (1975). The changing relation between mortality and level of economic development. *Population Studies*, 29(2), 231–248.
