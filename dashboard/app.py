import streamlit as st
import plotly.express as px
from src.analytics import daily_kpis, funnel, top_products
from src.cohorts import cohort_retention, repeat_customer_summary
from src.alert_engine import build_alerts

st.set_page_config(page_title="RetailPulse", layout="wide")
st.title("RetailPulse | E-commerce BI & Early Warning")
st.caption("Behavioral and transaction-activity metrics only; source data does not contain reliable revenue values.")

try:
    daily = daily_kpis()
    if daily.empty:
        st.info("No warehouse data found. Run python -m src.run_pipeline first.")
        st.stop()

    latest = daily.sort_values("activity_date").iloc[-1]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Active visitors", f"{int(latest.active_visitors):,}")
    c2.metric("Active sessions", f"{int(latest.active_sessions):,}")
    c3.metric("Product views", f"{int(latest.product_views):,}")
    c4.metric("Purchase events", f"{int(latest.purchase_events):,}")

    st.subheader("Daily performance")
    metric = st.selectbox("Select KPI", [
        "active_visitors", "active_sessions", "product_views",
        "add_to_cart_events", "purchase_events", "purchasers"
    ])
    st.plotly_chart(px.line(daily, x="activity_date", y=metric, markers=True),
                    use_container_width=True)

    st.subheader("Early warning alerts")
    alerts = build_alerts(daily)
    if alerts.empty:
        st.info("No alerts met the configured screening threshold.")
    else:
        st.dataframe(alerts.sort_values(["activity_date", "severity"],
                                        ascending=[False, True]), use_container_width=True)

    st.subheader("Session funnel")
    st.dataframe(funnel(), use_container_width=True)
    st.subheader("Top products by purchase activity")
    st.dataframe(top_products(), use_container_width=True)
    st.subheader("Customer cohorts")
    cohorts = cohort_retention()
    if cohorts.empty:
        st.info("No cohort data available.")
    else:
        st.dataframe(cohorts, use_container_width=True)
    st.dataframe(repeat_customer_summary(), use_container_width=True)

except Exception as exc:
    st.error(f"Dashboard could not load data: {exc}")
    st.info("Confirm PostgreSQL is running, .env is configured, and the pipeline has completed.")
