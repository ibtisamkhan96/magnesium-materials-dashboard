# Magnesium, Materials Data Series #13

An interactive data dashboard and LinkedIn carousel on the lightest structural metal, and the supply risk hiding underneath it. Magnesium is about 36% lighter than aluminium and 78% lighter than steel, and it is one of the most abundant elements on Earth, even dissolved in seawater. Yet roughly 86% of it is made in one country, and in 2021 a Chinese output cut nearly stopped European car plants.

Part of my Materials Data Series, where I take one material at a time and tell it as a materials engineer who works in data. Steel, aluminium, copper, rare earths, lithium, nickel, cobalt, titanium, graphite, silicon, silver and tin came first. Tungsten is next.

**Live dashboard:** _(deploy `index.html` to Netlify/GitHub Pages)_

---

## What's inside

| File | What it is |
|------|-----------|
| `index.html` | Interactive Chart.js dashboard, 5 tabs: Production & Geography (with a highlighted world map), How Light It Is, Where It Goes, Supply & Risk, Why It Matters |
| `fetch_data.py` | Reproducible Python pipeline that compiles the cited figures into `data/*.csv` |
| `data/*.csv` | Tidy datasets (production, smelter capacity, end uses, densities, price history, supply concentration, scale anchors) |
| `carousel/index.html` | 9-slide LinkedIn carousel (1080x1080) |
| `Magnesium_Materials_Carousel.pdf` | Exported carousel, ready to upload |
| `linkedin-post.txt` | Post caption, with the LinkedIn document title and GitHub slug at the top |

## Reproduce the data

```bash
python fetch_data.py      # writes data/*.csv
```

The dashboard embeds the same numbers in JS so it runs from `file://` with no server.

## What the data shows

- The world made about **1.1 million tonnes of primary magnesium in 2025**, roughly **35 kg every second**. **China produced about 86%** of it (about 950,000 tonnes), more than fifteen times the next producer, Russia.
- Magnesium is the **lightest structural metal** at **1.74 g/cm³**, about **36% lighter than aluminium** and **78% lighter than steel**. That is why it goes into die-cast car parts and aluminium alloys: lighter vehicles burn less fuel and drive further.
- US primary consumption (the cleanest official end-use split, USGS 2025) is **castings 69%**, aluminium-base alloys 15%, steel desulphurisation 9%, other 7%. The dominant theme is lightweighting.
- Supply is extraordinarily **concentrated**: China is about **86% of production** and **82% of smelter capacity** (about 1,480 of 1,800 kt), with no large second source. The US still owns an idled plant of about 64 kt.
- This is an **abundance, not scarcity** story. Magnesium is in dolomite, brines and seawater (about 1.3 kg per cubic metre of ocean). The risk is processing concentration: in **late 2021** China cut output and European spot prices jumped roughly fourfold toward **$10,000 a tonne**, with carmakers weeks from halting lines.

## Sources

USGS Mineral Commodity Summaries 2026, the Magnesium Metal chapter (world primary production by country for 2024 and 2025, smelter capacity, US consumption split, European and US prices, recycling). The 2021 European spot spike and the abundance of magnesium resources are from USGS reporting. Densities are standard reference values.

Production and capacity in thousand tonnes. The end-use split is US primary magnesium consumption, labelled as such. Prices are European free-market annual averages; the 2021 figure near $10,000/t was an intra-year spot peak, not an annual average. Figures rounded and attributed.

---

*Built by Ibtisam Ahmed Khan · June 2026 · [linkedin.com/in/ibtisam-ahmed-khan](https://linkedin.com/in/ibtisam-ahmed-khan)*
