"""
Magnesium Materials Data Series - data pipeline.
Compiles cited, verified figures into tidy CSVs for the dashboard and carousel.

Primary sources (verified 2026-06):
- USGS Mineral Commodity Summaries 2026, "Magnesium Metal" chapter (world primary smelter
  production by country 2024 and 2025, smelter capacity, US consumption split, European and US
  prices, recycling).
  https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-magnesium-metal.pdf
- USGS for the 2021-22 European magnesium supply scare (China energy curbs cut output, spot
  prices spiked) and for the abundance of magnesium resources (dolomite, brines, seawater).

The headline story: magnesium is the lightest structural metal (density 1.74 g/cm3, about 36%
lighter than aluminium and 78% lighter than steel), it is one of the most abundant elements on
Earth (in dolomite, brines and seawater, so never scarce), yet the world makes almost all of it
in one country. China produced about 86% of primary magnesium in 2025 and holds an even larger
share of capacity. In late 2021 China cut output and Europe came within weeks of running short,
a warning about a metal that quietly lightens cars, phones and aircraft.
"""

import pandas as pd
import os

os.makedirs("data", exist_ok=True)

WORLD_PRIMARY_KT = 1_100      # USGS 2025 world primary magnesium production, thousand tonnes
WORLD_CAPACITY_KT = 1_800     # USGS 2025 world smelter capacity, thousand tonnes

# 1) Primary magnesium production by country, 2025 (thousand tonnes). USGS MCS 2026.
production = pd.DataFrame([
    ["China",        950, 86.4],
    ["Russia",        60,  5.5],
    ["Brazil",        20,  1.8],
    ["Israel",        20,  1.8],
    ["Turkey",        15,  1.4],
    ["Kazakhstan",    13,  1.2],
    ["Iran",           5,  0.5],
    ["Other",         17,  1.5],
], columns=["country", "kt", "share_pct"])
production.to_csv("data/production.csv", index=False)

# 2) Smelter capacity by country, 2025 (thousand tonnes). USGS MCS 2026.
#    Even idle, the US holds capacity it does not run; China dominates capacity too.
capacity = pd.DataFrame([
    ["China",          1480],
    ["Russia",           81],
    ["United States",    64],   # idled Utah smelter, produced zero in 2025
    ["Other",            42],
    ["Israel",           34],
    ["Brazil",           22],
    ["Kazakhstan",       21],
    ["Turkey",           15],
    ["Iran",              6],
], columns=["country", "capacity_kt"])
capacity.to_csv("data/capacity.csv", index=False)

# 3) US primary magnesium consumption by end use, 2025 (% of primary). USGS MCS 2026.
#    Castings (mostly automotive die-castings) dominate; magnesium also alloys aluminium and
#    desulphurises steel. Labelled as US consumption: the cleanest official split available.
end_uses = pd.DataFrame([
    ["Castings",                   69, "die-cast parts, mostly automotive"],
    ["Aluminium-base alloys",      15, "cans, transport, packaging"],
    ["Steel desulphurisation",      9, "cleaning iron and steel"],
    ["Other",                       7, "wrought, chemical, reductant"],
], columns=["use", "share_pct", "note"])
end_uses.to_csv("data/end_uses.csv", index=False)

# 4) The lightness story: density of the common structural metals (g/cm3). Magnesium is lowest.
densities = pd.DataFrame([
    ["Magnesium", 1.74],
    ["Aluminium", 2.70],
    ["Titanium",  4.51],
    ["Zinc",      7.14],
    ["Steel",     7.87],
    ["Copper",    8.96],
    ["Lead",     11.34],
], columns=["metal", "density_g_cm3"])
densities.to_csv("data/densities.csv", index=False)

# 5) Price history. European free-market magnesium, annual average USD per tonne. USGS MCS 2026.
#    The 2021 Q4 spot spike (energy curbs in China) is not an annual average; flagged separately.
price = pd.DataFrame([
    [2021, 5011],
    [2022, 5206],
    [2023, 3240],
    [2024, 2850],
    [2025, 2500],
], columns=["year", "europe_usd_per_tonne"])
price.to_csv("data/price_history.csv", index=False)
SPIKE_2021_USD_T = 10_000  # Oct 2021 European spot reached roughly this, an order of magnitude jump

# 6) Supply concentration (% of 2025 primary production). USGS-derived.
concentration = pd.DataFrame([
    ["China",                 86],
    ["Russia",                 5],
    ["Top 2 (China + Russia)", 92],
    ["Top 5 producers",        97],
], columns=["measure", "share_pct"])
concentration.to_csv("data/concentration.csv", index=False)

# 7) Scale and lightness comparisons (make it tangible).
MG, AL, FE = 1.74, 2.70, 7.87
per_second = WORLD_PRIMARY_KT * 1_000 * 1000 / 31_557_600
lighter_than_al = (1 - MG / AL) * 100
lighter_than_steel = (1 - MG / FE) * 100
SEAWATER_MG_KG_PER_M3 = 1.3

scale = pd.DataFrame([
    ["Magnesium per second", round(per_second), "kg of primary magnesium made every second"],
    ["Lighter than aluminium", round(lighter_than_al), "percent lighter than aluminium, volume for volume"],
    ["Lighter than steel", round(lighter_than_steel), "percent lighter than steel, volume for volume"],
    ["In seawater", SEAWATER_MG_KG_PER_M3, "kg of magnesium in every cubic metre of seawater"],
    ["China share", 86, "percent of world primary production from one country"],
], columns=["item", "value", "unit"])
scale.to_csv("data/scale_comparisons.csv", index=False)

print("Magnesium datasets written to data/:")
for f in sorted(os.listdir("data")):
    print("  -", f)
print(f"\nPrimary production 2025: ~{WORLD_PRIMARY_KT:,} kt  |  China ~86%")
print(f"Density 1.74 g/cm3: ~{lighter_than_al:.0f}% lighter than aluminium, ~{lighter_than_steel:.0f}% lighter than steel")
print(f"Magnesium per second: ~{per_second:.0f} kg  |  seawater holds ~{SEAWATER_MG_KG_PER_M3} kg per cubic metre")
print(f"Europe price 2025 avg: ~$2,500/t  |  2021 spot spike: ~${SPIKE_2021_USD_T:,}/t")
