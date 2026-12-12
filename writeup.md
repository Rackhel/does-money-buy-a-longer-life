# Short write-up: Does Money Buy a Longer Life?

Rackhel (91599044X) · DSCP final project, EDA track · NTNU

**Objective.** Rich countries live longer, but is money what makes people live longer? Using data on 160 countries from 1950 to 2023 (UN life expectancy, Maddison GDP, UNAIDS HIV prevalence, WHO health spending and UNDP schooling, via Our World in Data), I asked six questions: how life expectancy changed by continent, what shape the income–life link has, whether that link changed over time, whether countries that got richer also gained more years, what explains the countries income cannot, and what typical paths countries followed. A stress test on COVID-19 asks whether money protected countries in 2020–21.

**Method.** I merged seven datasets into one country-year table, checked it for duplicates, impossible values and coverage, kept countries with at least one million people, and cross-checked it against the original Gapminder data (r = 0.97). I used group-by aggregation, least-squares regression on log GDP, cross-validation to compare models, the bootstrap for confidence intervals, long differences to compare each country with itself, residual analysis, and k-means clustering of 70-year trajectories. Every result is exported to the project website, so the page and the notebook always match.

**Findings.**

1. Every continent gained 17–31 years since 1950, and the gap between continents narrowed from 23.8 to 14.6 years. Africa stalled in the 1990s (HIV/AIDS) and recovered after 2000.
2. Income alone explains 73% of the differences between countries in 2019. The relationship is logarithmic: each 10× rise in income goes with about 13.6 more years.
3. The whole curve rose. At a fixed income of $5,000, expected life went from 54.2 years (1950) to 68.5 (2022), and the cost of being poor fell from 20.5 to 12.5 years per tenfold income gap.
4. Within countries, income growth barely predicts gains (r = 0.15); countries with zero growth still gained about 18 years.
5. HIV prevalence explains 44% of Africa's unexplained gap. Schooling and health spending add little once income is known, because they rise almost in step with it.
6. In COVID-19, richer countries lost slightly *more* years (r = −0.18). Latin America was hit hardest.

**Conclusion.** Money buys a longer life at any single moment, with sharply diminishing returns, but it is not what made the world live longer. Most of the gain came from cheap, spreading knowledge (vaccines, antibiotics, sanitation, HIV treatment) that lifted poor and rich countries alike.

**Limitations.** Country averages hide inequality inside countries; correlation is not causation; HIV data is missing for about 25 countries; and the clusters depend on the chosen number of groups.
