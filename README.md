# Bundesliga Match Intelligence

An end-to-end sports analytics project using 6 seasons (2020/21–2025/26) of German Bundesliga (`bl1` and `bl2`) match data from the free OpenLigaDB API.

## What's Inside
* **`Untitled2.ipynb`** — Complete Colab notebook that downloads raw match JSON from OpenLigaDB, flattens it into a SQLite database (`bundesliga.db`), computes Elo ratings, and plots home-advantage trends.
* **`bundesliga.db`** — SQLite database containing 3,672 matches in `fact_match` with pre-match Elo ratings (`home_elo_before`, `away_elo_before`).
* **`app (1).py`** — Interactive Streamlit dashboard featuring:
  * **Time Machine Table:** Select any league, season, and matchday slider to view standings as of that exact week.
  * **Home Advantage Lab:** Bar chart showing home win percentage by season.

## Key Insights
* **Top Peak Elo Rating:** FC Bayern München reached the highest Elo rating (**1843.0**), followed by Bayer 04 Leverkusen (**1775.2**) and Borussia Dortmund (**1740.3**).
* **Home Advantage:** Bundesliga 1 home win rates fluctuated between **38.6%** and **47.4%** across the analyzed seasons.

## How to Run the Dashboard Locally
```bash
pip install streamlit pandas plotly
streamlit run "app (1).py"
