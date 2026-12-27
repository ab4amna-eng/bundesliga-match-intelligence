import sqlite3
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Bundesliga Match Intelligence", layout="wide")
st.title("Bundesliga Match Intelligence")

@st.cache_data
def load_data():
    conn = sqlite3.connect("bundesliga.db")
    df = pd.read_sql("SELECT * FROM fact_match", conn)
    conn.close()
    return df

df = load_data()
league = st.sidebar.selectbox("Select League", sorted(df["league"].unique()))
season = st.sidebar.selectbox("Select Season", sorted(df["season"].unique(), reverse=True))
max_md = int(df[(df["league"] == league) & (df["season"] == season)]["matchday"].max())
matchday = st.sidebar.slider("Matchday (Time Machine)", 1, max_md, max_md)

fdf = df[(df["league"] == league) & (df["season"] == season) & (df["matchday"] <= matchday)]
teams = {}
for _, r in fdf.iterrows():
    for t, gf, ga in [(r["home_team"], r["home_goals"], r["away_goals"]),
                      (r["away_team"], r["away_goals"], r["home_goals"])]:
        if t not in teams:
            teams[t] = {"Team": t, "MP": 0, "W": 0, "D": 0, "L": 0, "GF": 0, "GA": 0, "Pts": 0}
        teams[t]["MP"] += 1
        teams[t]["GF"] += gf
        teams[t]["GA"] += ga
        if gf > ga: teams[t]["W"] += 1; teams[t]["Pts"] += 3
        elif gf == ga: teams[t]["D"] += 1; teams[t]["Pts"] += 1
        else: teams[t]["L"] += 1

table = pd.DataFrame(teams.values())
table["GD"] = table["GF"] - table["GA"]
table = table.sort_values(["Pts", "GD", "GF"], ascending=False).reset_index(drop=True)
table.index += 1
st.subheader(f"Time Machine Table — {league.upper()} {season}/{season+1} (After Matchday {matchday})")
st.dataframe(table, use_container_width=True)

ldf = df[df["league"] == league].copy()
ldf["home_win"] = (ldf["home_goals"] > ldf["away_goals"]).astype(int)
home_stats = ldf.groupby("season")["home_win"].mean().reset_index()
home_stats["home_win_pct"] = (home_stats["home_win"] * 100).round(1)
fig = px.bar(home_stats, x="season", y="home_win_pct", text="home_win_pct",
             title="Home Win % by Season")
st.plotly_chart(fig, use_container_width=True)
