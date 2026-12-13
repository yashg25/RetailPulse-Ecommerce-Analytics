from sqlalchemy import create_engine,text
from .config import DATABASE_URL,ROOT
engine=create_engine(DATABASE_URL,pool_pre_ping=True)
def execute_schema():
 sql=(ROOT/'sql/01_schema.sql').read_text(encoding='utf-8')
 with engine.begin() as c:
  for stmt in sql.split(';'):
   if stmt.strip(): c.execute(text(stmt))
def refresh_marts():
 with engine.begin() as c:
  for v in ('mart_daily_kpis','mart_funnel','mart_product_performance'): c.execute(text(f'REFRESH MATERIALIZED VIEW {v}'))
