# IPL Player Performance & Impact Analytics Dashboard (2008–2024)

This project analyzes ball-by-ball IPL data from 2008 to 2024 (`1,095` matches and `260,920` deliveries) and presents the results in a Streamlit dashboard.

## What This Project Does
- **Data Cleaning (`notebooks/01_eda_and_cleaning.ipynb`):** Fixes split season labels (`2007/08`, `2009/10`, `2020/21`), standardizes team names across renamed franchises, handles missing target values for abandoned matches, and merges match and delivery tables.
- **Feature Engineering & Stats (`notebooks/02_feature_engineering_and_stats.ipynb`):** Calculates batting and bowling impact scores (`0–100`) for players with at least `300` balls (`168` batters and `190` bowlers), giving extra weight to death-over performance (overs 16–20). Also compares death-over run rates between winning and losing innings (`10.91` vs. `9.04` runs/over; Welch's `t = 15.02`, `p = 2.29e-48`; Mann-Whitney U `p = 3.80e-44`).
- **Visualizations & Dashboard (`notebooks/03_eda_and_visualizations.ipynb`, `app.py`):** Generates charts in `reports/figures/` and runs an interactive Streamlit app with tabs for batting impact, bowling impact, and match trends.

## Project Files
- `app.py` — Streamlit dashboard
- `notebooks/` — Cleaning, feature engineering/stats, and visualization notebooks
- `reports/figures/` — Saved PNG charts
- `docs/IPL_Dashboard_Final_Report.docx` — Project report

## How to Run
Install the required packages:

```bash
pip install pandas numpy scipy matplotlib seaborn plotly streamlit
```

Start the dashboard:

```bash
streamlit run app.py
```
