"""Lightweight driver analysis for changes in behavioral KPIs."""
import pandas as pd
from .db import engine

def product_driver_comparison(start_date, end_date):
    """Compare product engagement in a current period with the immediately prior equal-length period."""
    sql = """
    WITH bounds AS (
      SELECT %(start)s::date AS current_start, %(end)s::date AS current_end,
             (%(start)s::date - (%(end)s::date - %(start)s::date + 1)) AS prior_start
    ), counts AS (
      SELECT f.item_id,
        count(*) FILTER (WHERE f.event_type='view'
          AND f.event_ts::date BETWEEN b.prior_start AND b.current_start - 1) AS prior_views,
        count(*) FILTER (WHERE f.event_type='view'
          AND f.event_ts::date BETWEEN b.current_start AND b.current_end) AS current_views,
        count(*) FILTER (WHERE f.event_type='addtocart'
          AND f.event_ts::date BETWEEN b.prior_start AND b.current_start - 1) AS prior_carts,
        count(*) FILTER (WHERE f.event_type='addtocart'
          AND f.event_ts::date BETWEEN b.current_start AND b.current_end) AS current_carts,
        count(*) FILTER (WHERE f.event_type='transaction'
          AND f.event_ts::date BETWEEN b.prior_start AND b.current_start - 1) AS prior_purchases,
        count(*) FILTER (WHERE f.event_type='transaction'
          AND f.event_ts::date BETWEEN b.current_start AND b.current_end) AS current_purchases
      FROM fact_events f CROSS JOIN bounds b
      WHERE f.item_id IS NOT NULL GROUP BY f.item_id
    )
    SELECT *, current_views-prior_views AS view_change,
              current_carts-prior_carts AS cart_change,
              current_purchases-prior_purchases AS purchase_change
    FROM counts
    ORDER BY purchase_change ASC, view_change ASC
    LIMIT 50
    """
    return pd.read_sql(sql, engine, params={"start": start_date, "end": end_date})

def event_mix_by_day():
    sql = """
    SELECT event_ts::date AS activity_date, event_type,
           count(*) AS event_count,
           count(distinct visitor_id) AS unique_visitors
    FROM fact_events
    GROUP BY 1,2 ORDER BY 1,2
    """
    return pd.read_sql(sql, engine)
