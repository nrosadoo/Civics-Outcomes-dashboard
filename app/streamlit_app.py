import os, json
import pandas as pd
import plotly.express as px
import streamlit as st
from sqlalchemy import create_engine

DB_URL = os.getenv("DATABASE_URL", "sqlite:///./civics.sqlite")
engine = create_engine(DB_URL, future=True)

st.set_page_config(page_title="Civics Outcomes Dashboard", layout="wide")
st.title("Civics Education Outcomes Dashboard")
st.caption("Track proficiency, equity gaps, and trends.")

@st.cache_data(ttl=300)
def load_analytics():
    with engine.begin() as conn:
        df = pd.read_sql("SELECT * FROM analytics", conn)
    return df

@st.cache_data(ttl=300)
def load_metrics():
    path = "data/processed/metrics.json"
    if os.path.exists(path):
        return json.loads(open(path).read())
    return {}

with st.sidebar:
    st.header("Filters")
    df = load_analytics()
    states = sorted(df["state"].dropna().unique().tolist())
    state = st.selectbox("State", options=["All"] + states)
    sub_df = df if state == "All" else df[df.state == state]
    districts = sorted(sub_df["district_name"].dropna().unique().tolist())
    district = st.selectbox("District", options=["All"] + districts)
    years = sorted(sub_df["year"].dropna().unique().tolist())
    if not years:
        st.warning("No data for the selected filters.")
        st.stop()
    year = st.select_slider("Year", options=years, value=years[-1])

if state != "All":
    df = df[df.state == state]
if district != "All":
    df = df[df.district_name == district]
df_year = df[df.year == year] if year is not None else df.copy()

col1, col2, col3 = st.columns(3)
if not df_year.empty:
    kpi_prof = df_year["civics_proficiency_rate"].mean()
    kpi_part = df_year["civics_participation_rate"].mean()
    kpi_meets = df_year["meets_target"].mean() * 100
    col1.metric("Avg Proficiency", f"{kpi_prof:.1f}%")
    col2.metric("Avg Participation", f"{kpi_part:.1f}%")
    col3.metric("% Meeting Target (>=60%)", f"{kpi_meets:.1f}%")
else:
    st.info("No data for selected filters.")

st.markdown("---")

if not df.empty:
    trend = df.groupby(["year"], as_index=False)["civics_proficiency_rate"].mean()
    fig = px.line(trend, x="year", y="civics_proficiency_rate", markers=True, title="Proficiency Trend")
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    if not df_year.empty:
        fig1 = px.scatter(
            df_year, x="pct_frl", y="civics_proficiency_rate",
            color="district_name", title="Equity Lens: Proficiency vs %FRL",
            hover_data=["state", "district_name"]
        )
        st.plotly_chart(fig1, use_container_width=True)

with right:
    if not df_year.empty:
        fig2 = px.scatter(
            df_year, x="pct_ell", y="civics_proficiency_rate",
            color="district_name", title="Equity Lens: Proficiency vs %ELL",
            hover_data=["state", "district_name"]
        )
        st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

metrics = load_metrics()
if metrics:
    st.subheader("Model Metrics")
    for name, res in metrics.items():
        st.json({name: {"auc": round(res.get("auc", 0), 3)}})
else:
    st.caption("Run `python -m src.modeling` to generate metrics.")

st.markdown("Built by Nathalia Rosado · MIT License")
