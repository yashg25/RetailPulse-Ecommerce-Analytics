"""Customer cohort and repeat-activity analytics for RetailPulse."""
import pandas as pd
from .db import engine

COHORT_SQL = """
WITH visitor_cohorts AS (
  SELECT visitor_id, date_trunc('month', min(event_ts))::date AS cohort_month
  FROM fact_events GROUP BY visitor_id
), customer_month AS (
  SELECT f.visitor_id, c.cohort_month,
         date_trunc('month', f.event_ts)::date AS activity_month,
         bool_or(f.event_type = 'transaction') AS purchased
  FROM fact_events f JOIN visitor_cohorts c USING (visitor_id)
  GROUP BY f.visitor_id, c.cohort_month, date_trunc('month', f.event_ts)
), indexed AS (
  SELECT cohort_month, activity_month,
         ((extract(year from activity_month)-extract(year from cohort_month))*12
          + extract(month from activity_month)-extract(month from cohort_month))::int AS month_number,
         count(distinct visitor_id) AS active_visitors,
         count(distinct visitor_id) FILTER (WHERE purchased) AS purchasers
  FROM customer_month GROUP BY 1,2
)
SELECT cohort_month, activity_month, month_number, active_visitors, purchasers
FROM indexed ORDER BY cohort_month, month_number
"""

def cohort_retention():
    """Return monthly activity cohorts; this is not purchase-only retention."""
    return pd.read_sql(COHORT_SQL, engine)

def repeat_customer_summary():
    sql = """
    WITH activity AS (
      SELECT visitor_id, count(DISTINCT transaction_id) FILTER
        (WHERE event_type='transaction' AND transaction_id IS NOT NULL) AS orders
      FROM fact_events GROUP BY visitor_id
    )
    SELECT count(*) AS visitors,
           count(*) FILTER (WHERE orders > 0) AS purchasers,
           count(*) FILTER (WHERE orders > 1) AS repeat_purchasers,
           round(100.0 * count(*) FILTER (WHERE orders > 1)
             / nullif(count(*) FILTER (WHERE orders > 0),0),2) AS repeat_purchaser_rate_pct
    FROM activity
    """
    return pd.read_sql(sql, engine)
