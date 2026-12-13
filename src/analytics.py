import pandas as pd
from .db import engine
def daily_kpis(): return pd.read_sql('SELECT * FROM mart_daily_kpis ORDER BY activity_date',engine)
def funnel(): return pd.read_sql('SELECT * FROM mart_funnel',engine)
def top_products(limit=20): return pd.read_sql('SELECT * FROM mart_product_performance ORDER BY purchase_events DESC,views DESC LIMIT %(n)s',engine,params={'n':limit})
