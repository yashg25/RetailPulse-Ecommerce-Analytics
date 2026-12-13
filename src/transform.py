from sqlalchemy import text
from .db import engine
def build_warehouse():
 with engine.begin() as c:
  c.execute(text('''INSERT INTO dim_visitors SELECT visitorid,MIN(to_timestamp(timestamp_ms/1000.0)),MAX(to_timestamp(timestamp_ms/1000.0)) FROM stg_events GROUP BY visitorid ON CONFLICT(visitor_id) DO UPDATE SET first_seen=EXCLUDED.first_seen,last_seen=EXCLUDED.last_seen'''))
  c.execute(text('''INSERT INTO dim_categories SELECT categoryid,parentid FROM stg_category_tree ON CONFLICT(category_id) DO UPDATE SET parent_id=EXCLUDED.parent_id'''))
  c.execute(text('TRUNCATE fact_events'))
  c.execute(text('''INSERT INTO fact_events WITH o AS(SELECT *,to_timestamp(timestamp_ms/1000.0) ts,LAG(to_timestamp(timestamp_ms/1000.0)) OVER(PARTITION BY visitorid ORDER BY timestamp_ms,source_row_id) prev FROM stg_events),m AS(SELECT *,CASE WHEN prev IS NULL OR ts-prev>INTERVAL '30 minutes' THEN 1 ELSE 0 END new_s FROM o),n AS(SELECT *,SUM(new_s) OVER(PARTITION BY visitorid ORDER BY ts,source_row_id) sess FROM m) SELECT source_row_id,visitorid,itemid,ts,event,transactionid,sess FROM n'''))
