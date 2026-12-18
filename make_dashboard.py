"""
make_dashboard.py
Builds a one-page dashboard about Egypt (2000-2024) from World Bank Open Data.

Data file: egypt-indicators-2000-2024.csv
Outputs:   egypt-dashboard.png and egypt-dashboard.pdf

Run it with:  python3 make_dashboard.py
"""

import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------------- 1. Load data
df = pd.read_csv("egypt-indicators-2000-2024.csv")

years = df["year"]
pop_m = df["population_total"] / 1_000_000          # population in millions
gdp_pc = df["gdp_per_capita_usd"]                   # US$ per person
unemp = df["unemployment_pct"]                      # %
infl = df["inflation_pct"]                          # %

latest = df.iloc[-1]
prev = df.iloc[-2]

# ---------------------------------------------------------------- 2. Page setup
NAVY = "#12395B"
BLUE = "#1a5fb4"
GREEN = "#2a9d8f"
ORANGE = "#e76f51"
PURPLE = "#6a4c93"
GREY = "#5b6b7c"

fig = plt.figure(figsize=(15, 8.5), dpi=200, facecolor="#F5F7FA")

# Title bar
ax_title = fig.add_axes([0, 0.87, 1, 0.13])
ax_title.set_facecolor(NAVY)
ax_title.set_xticks([]); ax_title.set_yticks([])
for side in ax_title.spines.values():
    side.set_visible(False)
ax_title.text(0.035, 0.62, "Egypt: Population, Income and Prices, 2000-2024",
              color="white", fontsize=25, fontweight="bold", va="center")
ax_title.text(0.035, 0.26, "World Bank Open Data  |  Egypt (EGY)  |  25 years",
              color="#B9CBE0", fontsize=13, va="center")

# ---------------------------------------------------------------- 3. KPI cards
def kpi_card(x, label, value, note, note_color):
    ax = fig.add_axes([x, 0.665, 0.28, 0.165])
    ax.set_facecolor("white")
    ax.set_xticks([]); ax.set_yticks([])
    for side in ax.spines.values():
        side.set_color("#D6DEE8"); side.set_linewidth(1.2)
    ax.text(0.06, 0.78, label.upper(), color=GREY, fontsize=11, fontweight="bold")
    ax.text(0.06, 0.42, value, color=NAVY, fontsize=30, fontweight="bold", va="center")
    ax.text(0.06, 0.13, note, color=note_color, fontsize=11)

kpi_card(0.035, "Population, 2024", f"{latest['population_total']/1e6:.1f} M",
         f"+{(latest['population_total']/prev['population_total']-1)*100:.1f}% vs 2023", GREEN)

kpi_card(0.36, "GDP per capita, 2024", f"${latest['gdp_per_capita_usd']:,.0f}",
         f"{(latest['gdp_per_capita_usd']/prev['gdp_per_capita_usd']-1)*100:+.1f}% vs 2023", ORANGE)

kpi_card(0.685, "Unemployment, 2024", f"{latest['unemployment_pct']:.1f}%",
         f"{latest['unemployment_pct']-prev['unemployment_pct']:+.1f} pts vs 2023", GREY)

# ---------------------------------------------------------------- 4. Charts
def style(ax, title):
    ax.set_facecolor("white")
    ax.set_title(title, color=NAVY, fontsize=14, fontweight="bold", loc="left", pad=14)
    ax.grid(axis="y", color="#E3E9F0", linewidth=1)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#C9D4E0")
    ax.spines["bottom"].set_color("#C9D4E0")
    ax.tick_params(colors=GREY, labelsize=10)
    ax.set_xticks([2000, 2005, 2010, 2015, 2020, 2024])

# Chart 1 - population
ax1 = fig.add_axes([0.045, 0.16, 0.27, 0.44])
style(ax1, "Population is rising steadily")
ax1.fill_between(years, pop_m, color=BLUE, alpha=0.15)
ax1.plot(years, pop_m, color=BLUE, linewidth=2.6)
ax1.set_ylabel("Millions of people", color=GREY, fontsize=10)
ax1.annotate(f"{pop_m.iloc[-1]:.1f} M", xy=(years.iloc[-1], pop_m.iloc[-1]),
             xytext=(-8, 14), textcoords="offset points", color=BLUE,
             fontsize=11, fontweight="bold", ha="right")

# Chart 2 - GDP per capita
ax2 = fig.add_axes([0.365, 0.16, 0.27, 0.44])
style(ax2, "Income per person fell back after 2022")
ax2.plot(years, gdp_pc, color=GREEN, linewidth=2.6, marker="o", markersize=3.5)
ax2.set_ylabel("US$ per person (current prices)", color=GREY, fontsize=10)
peak_year = years[gdp_pc.idxmax()]
ax2.annotate(f"peak ${gdp_pc.max():,.0f}\n{peak_year}", xy=(peak_year, gdp_pc.max()),
             xytext=(-10, -34), textcoords="offset points", color=GREEN,
             fontsize=10, fontweight="bold", ha="right")

# Chart 3 - unemployment and inflation
ax3 = fig.add_axes([0.685, 0.16, 0.27, 0.44])
style(ax3, "Inflation spiked, unemployment eased")
ax3.plot(years, unemp, color=ORANGE, linewidth=2.6, label="Unemployment (%)")
ax3.plot(years, infl, color=PURPLE, linewidth=2.6, label="Inflation (%)")
ax3.set_ylabel("Percent", color=GREY, fontsize=10)
ax3.legend(frameon=False, fontsize=10, loc="upper left")
ax3.annotate(f"{infl.iloc[-1]:.0f}%", xy=(years.iloc[-1], infl.iloc[-1]),
             xytext=(-6, -20), textcoords="offset points", color=PURPLE,
             fontsize=10, fontweight="bold", ha="right")

# ---------------------------------------------------------------- 5. Footer
fig.text(0.045, 0.055,
         "Source: World Bank Open Data - indicators SP.POP.TOTL, NY.GDP.PCAP.CD, "
         "SL.UEM.TOTL.ZS, FP.CPI.TOTL.ZG (data last updated 16 Dec 2026).",
         fontsize=9, color=GREY)
fig.text(0.045, 0.025,
         "Inflation is the annual change in consumer prices. Unemployment is the ILO modelled estimate.",
         fontsize=9, color=GREY)

# ---------------------------------------------------------------- 6. Save
fig.savefig("egypt-dashboard.png", dpi=200, facecolor=fig.get_facecolor())
fig.savefig("egypt-dashboard.pdf", facecolor=fig.get_facecolor())
print("Saved egypt-dashboard.png and egypt-dashboard.pdf")
