import pandas as pd
import streamlit as st

st.set_page_config(page_title="COVID-19 Admissions Forecast", page_icon="🏥", layout="wide")

MODEL_COLS = {
    "Persistence": "persistence",
    "ETS (damped)": "ets",
    "Ridge": "ridge",
    "Ensemble": "ensemble",
}


@st.cache_data
def load():
    hist = pd.read_csv("data/covid_national.csv", parse_dates=["date"])
    bt = pd.read_csv("results/backtest.csv", parse_dates=["date"])
    metrics = pd.read_csv("results/metrics.csv")
    latest = pd.read_csv("results/latest_forecast.csv", parse_dates=["target_date"])
    return hist, bt, metrics, latest


hist, bt, metrics, latest = load()

st.title("🏥 COVID-19 Weekly Hospital Admissions Forecast")
st.caption(
    "US national weekly COVID-19 hospital admissions · 4-week-ahead forecasts · "
    "rolling-origin evaluation on the last 26 weeks"
)

# ---------- Headline numbers ----------
base_mae = metrics.loc[metrics["model"] == "Persistence", "MAE"].iloc[0]
best = metrics.loc[metrics["MAE"].idxmin()]
gain = (1 - best["MAE"] / base_mae) * 100

c1, c2, c3 = st.columns(3)
c1.metric("Best model (lowest MAE)", best["model"])
c2.metric("MAE", f"{best['MAE']:,.0f}")
c3.metric("vs persistence baseline", f"{gain:.1f}% lower MAE")

tab1, tab2, tab3 = st.tabs(["📈 Backtest", "🔮 Latest forecast", "📊 Model comparison"])

# ---------- Tab 1: backtest ----------
with tab1:
    chosen = st.multiselect(
        "Models to show", list(MODEL_COLS), default=["Persistence", "ETS (damped)", "Ridge", "Ensemble"]
    )
    show_hist = st.checkbox("Show full history", value=False)

    chart = bt.set_index("date")[["actual"] + [MODEL_COLS[m] for m in chosen]]
    chart = chart.rename(columns={"actual": "Actual", **{v: k for k, v in MODEL_COLS.items()}})
    if show_hist:
        full = hist.set_index("date")["admissions"].rename("History")
        chart = pd.concat([full, chart], axis=1)
    st.line_chart(chart)
    st.caption(
        "Each point is a 4-week-ahead forecast made 4 weeks earlier, "
        "using only data available at that time."
    )

# ---------- Tab 2: latest forecast ----------
with tab2:
    target = latest["target_date"].iloc[0].date()
    st.subheader(f"Forecast for week ending {target}")
    st.caption(f"Based on data up to {hist['date'].max().date()} (4 weeks earlier).")
    cols = st.columns(len(latest))
    for col, (_, r) in zip(cols, latest.iterrows()):
        col.metric(r["model"], f"{r['forecast']:,.0f}")
    st.info(
        "This dataset ends in April 2024, so this is a demonstration of the pipeline, "
        "not a real-time forecast."
    )

# ---------- Tab 3: comparison ----------
with tab3:
    tbl = metrics.copy()
    tbl["MAE"] = tbl["MAE"].round(0)
    tbl["MAPE"] = tbl["MAPE"].round(1).astype(str) + "%"
    tbl["directional_accuracy"] = tbl["directional_accuracy"].map(
        lambda v: "-" if pd.isna(v) else f"{v:.1f}%"
    )
    tbl.columns = ["Model", "MAE", "MAPE", "Directional accuracy"]
    st.dataframe(tbl, hide_index=True)
    st.bar_chart(metrics.set_index("model")["MAE"])
    st.caption("Lower MAE and MAPE are better. Persistence = 'next value equals the last observed value'.")

st.divider()
st.caption("Data: Kaggle – Weekly Hospital Respiratory Data and Metrics · Built with Streamlit")
