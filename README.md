# Egypt: Population, Income and Prices, 2000-2024

A small dataset and dashboard built from **World Bank Open Data** for Egypt.
Everything in the CSV is real data downloaded from the World Bank API. Nothing was made up or filled in.

## What is in this folder

| File | What it is |
| --- | --- |
| `egypt-indicators-2000-2024.csv` | The dataset: one row per year, 2000 to 2024 (25 rows). |
| `egypt-dashboard.png` | The dashboard picture (title, 3 KPI cards, 3 charts). Use this in the report or slide. |
| `egypt-dashboard.pdf` | The same dashboard as a PDF, if you prefer that. |
| `make_dashboard.py` | The Python code that draws the dashboard from the CSV. |

## The dataset

Source: World Bank Open Data, country **Egypt (EGY)**.

The API link looks like this (no key needed):

```
https://api.worldbank.org/v2/country/EGY/indicator/SP.POP.TOTL?format=json&per_page=100&date=2000:2024
```

The five columns come from these World Bank indicators:

| Column | Indicator code | Meaning |
| --- | --- | --- |
| `population_total` | SP.POP.TOTL | Population, total (number of people) |
| `gdp_current_usd` | NY.GDP.MKTP.CD | GDP, current US$ |
| `gdp_per_capita_usd` | NY.GDP.PCAP.CD | GDP per capita, current US$ |
| `unemployment_pct` | SL.UEM.TOTL.ZS | Unemployment, % of labour force (ILO modelled estimate) |
| `inflation_pct` | FP.CPI.TOTL.ZG | Inflation, consumer prices (annual %) |

All five indicators have a value for every year from 2000 to 2024, so the CSV has no gaps.
World Bank data was last updated on 16 December 2026.

## What each chart shows

**1. Population is rising steadily (area chart).**
Total population from 2000 to 2024, in millions. The line only goes up.

**2. Income per person fell back after 2022 (line chart).**
GDP per capita in current US dollars. It climbs from 2000 to 2022, then drops.

**3. Inflation spiked, unemployment eased (two lines).**
Unemployment and inflation on the same chart, both in percent. Inflation jumps up and down a lot; unemployment slowly goes down.

## Four things you can say in class

1. **Population grew by about 59%.** Egypt had 73.1 million people in 2000 and 116.5 million in 2024. That is roughly 1.8 million extra people every year.
2. **Income per person peaked in 2022 and then fell.** GDP per capita reached $4,233 in 2022, then dropped to $3,338 in 2024, about 21% lower.
3. **Unemployment is the lowest in the whole period.** It was 9.0% in 2000, peaked at 13.2% in 2013, and ended at 6.8% in 2024.
4. **Inflation is the most unstable number.** It stayed near 3% in 2000, then spiked to 29.5% in 2017 and 33.9% in 2023, before easing to 28.3% in 2024.

## One caveat worth mentioning

GDP and GDP per capita are in **current US dollars**, which means they are not adjusted for inflation or for the change in the Egyptian pound's exchange rate. So part of the fall after 2022 is the pound losing value, not only the economy shrinking. Saying this shows you understand the data.

## How to rebuild it

```
python3 make_dashboard.py
```

It needs `pandas` and `matplotlib`, and the CSV in the same folder.
