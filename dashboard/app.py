import streamlit as st
import plotly.express as px
from src.analytics import daily_kpis,funnel,top_products
from src.monitoring import flag_anomalies
st.set_page_config(page_title='RetailPulse',layout='wide'); st.title('RetailPulse | E-commerce BI'); st.caption('Behavioral and transaction-activity metrics only; no revenue data.')
try:
 d=daily_kpis()
 if d.empty: st.info('Run python -m src.run_pipeline first.'); st.stop()
 a,b,c,e=st.columns(4); latest=d.iloc[-1]
 a.metric('Active visitors',f"{int(latest.active_visitors):,}"); b.metric('Sessions',f"{int(latest.active_sessions):,}"); c.metric('Views',f"{int(latest.product_views):,}"); e.metric('Purchase events',f"{int(latest.purchase_events):,}")
 metric=st.selectbox('Daily metric',['active_visitors','active_sessions','product_views','add_to_cart_events','purchase_events']); st.plotly_chart(px.line(d,x='activity_date',y=metric,markers=True),use_container_width=True)
 st.subheader('Early warning signals'); alerts=flag_anomalies(d); ac=[x for x in alerts if x.endswith('_alert')]; st.dataframe(alerts.loc[alerts[ac].any(axis=1)],use_container_width=True)
 st.subheader('Session funnel'); st.dataframe(funnel(),use_container_width=True); st.subheader('Top products'); st.dataframe(top_products(),use_container_width=True)
except Exception as ex: st.error(str(ex)); st.info('Check PostgreSQL and your .env configuration.')
