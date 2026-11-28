import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------------------------------
# 1. Page Configuration & Data Loading
# ---------------------------------------------------------
st.set_page_config(
    page_title="IPL Player & Match Analytics Dashboard",
    page_icon="🏏",
    layout="wide"
)

@st.cache_data
def load_data():
    batting = pd.read_csv("data/batting_features.csv")
    bowling = pd.read_csv("data/bowling_features.csv")
    matches = pd.read_csv("data/matches_clean.csv")
    return batting, bowling, matches

batting, bowling, matches = load_data()

# ---------------------------------------------------------
# 2. Header & High-Level KPI Cards
# ---------------------------------------------------------
st.title("🏏 IPL Cricket Player & Match Analytics Dashboard (2008–2024)")
st.markdown(
    "Interactive exploration of engineered **Batting & Bowling Impact Indices**, "
    "Death-over performance (Overs 16–20), and historical match trends."
)

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total IPL Matches", f"{len(matches):,}")
k2.metric("Qualified Batters (300+ Balls)", f"{len(batting)}")
k3.metric("Qualified Bowlers (300+ Balls)", f"{len(bowling)}")
k4.metric("Top Batting / Bowling Index", f"{batting['bat_impact_index'].max():.1f} / {bowling['bowl_impact_index'].max():.1f}")

st.divider()

# ---------------------------------------------------------
# 3. Three Interactive Tabs
# ---------------------------------------------------------
tab_bat, tab_bowl, tab_match = st.tabs([
    "🏏 Batting Impact & Archetypes",
    "🎯 Bowling Impact & Economy",
    "📊 Match Trends & Hypothesis Proof"
])

# =========================================================
# TAB 1: BATTING IMPACT & ARCHETYPES
# =========================================================
with tab_bat:
    st.subheader("Batting Impact Leaderboard & Phase Archetypes")

    c1, c2, c3 = st.columns(3)
    min_balls_bat = c1.slider("Minimum Balls Faced", 300, 3000, 300, step=100)
    min_runs_bat = c2.slider("Minimum Total Runs", 0, 4000, 300, step=100)
    top_n_bat = c3.slider("Number of Top Batters to Display", 5, 25, 10)

    bat_filtered = batting[
        (batting["balls_faced"] >= min_balls_bat) &
        (batting["total_runs"] >= min_runs_bat)
    ].sort_values("bat_impact_index", ascending=False)

    col_left, col_right = st.columns(2)

    with col_left:
        top_bat = bat_filtered.head(top_n_bat).iloc[::-1]
        fig_bat_bar = px.bar(
            top_bat,
            x="bat_impact_index",
            y="batter",
            orientation="h",
            color="death_strike_rate",
            color_continuous_scale="YlOrRd",
            hover_data=["total_runs", "strike_rate", "death_strike_rate", "boundary_pct"],
            labels={
                "bat_impact_index": "Batting Impact Index (0–100)",
                "batter": "",
                "death_strike_rate": "Death SR"
            },
            title=f"Top {top_n_bat} Batters by Batting Impact Index"
        )
        fig_bat_bar.update_layout(height=450)
        st.plotly_chart(fig_bat_bar, use_container_width=True)

    with col_right:
        fig_bat_scatter = px.scatter(
            bat_filtered,
            x="strike_rate",
            y="death_strike_rate",
            size="total_runs",
            color="bat_impact_index",
            color_continuous_scale="YlOrRd",
            hover_name="batter",
            hover_data=["innings_played", "total_runs", "boundary_pct", "dot_ball_pct"],
            labels={
                "strike_rate": "Overall Strike Rate",
                "death_strike_rate": "Death-Over Strike Rate (16–20)",
                "bat_impact_index": "Impact Index"
            },
            title="Strike Rate vs. Death-Over Strike Rate (Bubble = Total Runs)"
        )
        fig_bat_scatter.add_vline(x=bat_filtered["strike_rate"].median(), line_dash="dash", line_color="gray")
        fig_bat_scatter.add_hline(y=bat_filtered["death_strike_rate"].median(), line_dash="dash", line_color="gray")
        fig_bat_scatter.update_layout(height=450)
        st.plotly_chart(fig_bat_scatter, use_container_width=True)

    st.markdown("### ⚔️ Head-to-Head Batter Comparison")
    b_col1, b_col2 = st.columns(2)
    batter_list = bat_filtered["batter"].tolist()
    if len(batter_list) >= 2:
        b1 = b_col1.selectbox("Select Batter 1", batter_list, index=0)
        b2 = b_col2.selectbox("Select Batter 2", batter_list, index=1)

        comp_bat = bat_filtered[bat_filtered["batter"].isin([b1, b2])][
            ["batter", "innings_played", "total_runs", "strike_rate", "death_strike_rate", "boundary_pct", "dot_ball_pct", "bat_impact_index"]
        ]
        st.dataframe(comp_bat.set_index("batter"), use_container_width=True)

# =========================================================
# TAB 2: BOWLING IMPACT & ECONOMY
# =========================================================
with tab_bowl:
    st.subheader("Bowling Impact Leaderboard & Death-Over Control")

    c1, c2, c3 = st.columns(3)
    min_balls_bowl = c1.slider("Minimum Balls Bowled", 300, 3000, 300, step=100)
    min_wkts_bowl = c2.slider("Minimum Wickets Taken", 0, 150, 15, step=5)
    top_n_bowl = c3.slider("Number of Top Bowlers to Display", 5, 25, 10)

    bowl_filtered = bowling[
        (bowling["balls_bowled"] >= min_balls_bowl) &
        (bowling["wickets"] >= min_wkts_bowl)
    ].sort_values("bowl_impact_index", ascending=False)

    col_left, col_right = st.columns(2)

    with col_left:
        top_bowl = bowl_filtered.head(top_n_bowl).iloc[::-1]
        fig_bowl_bar = px.bar(
            top_bowl,
            x="bowl_impact_index",
            y="bowler",
            orientation="h",
            color="economy_rate",
            color_continuous_scale="BuGn_r",
            hover_data=["wickets", "economy_rate", "death_economy", "dot_pct_bowler"],
            labels={
                "bowl_impact_index": "Bowling Impact Index (0–100)",
                "bowler": "",
                "economy_rate": "Economy"
            },
            title=f"Top {top_n_bowl} Bowlers by Bowling Impact Index"
        )
        fig_bowl_bar.update_layout(height=450)
        st.plotly_chart(fig_bowl_bar, use_container_width=True)

    with col_right:
        fig_bowl_scatter = px.scatter(
            bowl_filtered,
            x="economy_rate",
            y="death_economy",
            size="wickets",
            color="bowl_impact_index",
            color_continuous_scale="BuGn",
            hover_name="bowler",
            hover_data=["matches_bowled", "wickets", "dot_pct_bowler", "bowling_sr"],
            labels={
                "economy_rate": "Overall Economy Rate (Lower is Better)",
                "death_economy": "Death-Over Economy (Lower is Better)",
                "bowl_impact_index": "Impact Index"
            },
            title="Economy Rate vs. Death-Over Economy (Bubble = Wickets)"
        )
        fig_bowl_scatter.add_vline(x=bowl_filtered["economy_rate"].median(), line_dash="dash", line_color="gray")
        fig_bowl_scatter.add_hline(y=bowl_filtered["death_economy"].median(), line_dash="dash", line_color="gray")
        fig_bowl_scatter.update_layout(height=450)
        st.plotly_chart(fig_bowl_scatter, use_container_width=True)

    st.markdown("### ⚔️ Head-to-Head Bowler Comparison")
    w_col1, w_col2 = st.columns(2)
    bowler_list = bowl_filtered["bowler"].tolist()
    if len(bowler_list) >= 2:
        w1 = w_col1.selectbox("Select Bowler 1", bowler_list, index=0)
        w2 = w_col2.selectbox("Select Bowler 2", bowler_list, index=1)

        comp_bowl = bowl_filtered[bowl_filtered["bowler"].isin([w1, w2])][
            ["bowler", "matches_bowled", "wickets", "economy_rate", "death_economy", "dot_pct_bowler", "bowling_sr", "bowl_impact_index"]
        ]
        st.dataframe(comp_bowl.set_index("bowler"), use_container_width=True)

# =========================================================
# TAB 3: MATCH TRENDS & HYPOTHESIS PROOF
# =========================================================
with tab_match:
    st.subheader("Historical IPL Match Trends & Statistical Validation")

    season_col = "season" if "season" in matches.columns else matches.columns[1]
    seasons = ["All Seasons"] + sorted(matches[season_col].astype(str).unique().tolist())
    selected_season = st.selectbox("Filter by IPL Season", seasons)

    match_filtered = matches.copy()
    if selected_season != "All Seasons":
        match_filtered = match_filtered[match_filtered[season_col].astype(str) == selected_season]

    m_left, m_right = st.columns(2)

    with m_left:
        wins_df = match_filtered["winner"].dropna().value_counts().head(10).reset_index()
        wins_df.columns = ["Team", "Wins"]
        fig_wins = px.bar(
            wins_df.iloc[::-1],
            x="Wins",
            y="Team",
            orientation="h",
            color="Wins",
            color_continuous_scale="Blues",
            title=f"Most Successful Teams ({selected_season})"
        )
        st.plotly_chart(fig_wins, use_container_width=True)

    with m_right:
        if "toss_decision" in match_filtered.columns:
            toss_df = match_filtered["toss_decision"].value_counts().reset_index()
            toss_df.columns = ["Toss Decision", "Matches"]
            fig_toss = px.pie(
                toss_df,
                names="Toss Decision",
                values="Matches",
                hole=0.42,
                title=f"Toss Decision Split: Field vs. Bat ({selected_season})"
            )
            st.plotly_chart(fig_toss, use_container_width=True)

    st.info(
        "**Statistical Hypothesis Proof (Notebook 02):** Across 1,997 qualified IPL innings, "
        "**Winning Innings** average **10.91 runs/over** (median **10.67**) in the Death Overs (16–20), "
        "compared to **9.04 runs/over** (median **9.00**) for **Losing Innings** — "
        "verified via Welch's t-test (t = 15.02, p = 2.29e-48) and Mann-Whitney U test (p = 3.80e-44)."
    )