-- Additional customer analytics views for RetailPulse.
-- Run after sql/01_schema.sql has populated fact_events.
DROP MATERIALIZED VIEW IF EXISTS mart_customer_summary;
CREATE MATERIALIZED VIEW mart_customer_summary AS
SELECT visitor_id,
       min(event_ts) AS first_seen,
       max(event_ts) AS last_seen,
       count(*) AS total_events,
       count(*) FILTER (WHERE event_type='view') AS views,
       count(*) FILTER (WHERE event_type='addtocart') AS cart_events,
       count(*) FILTER (WHERE event_type='transaction') AS purchase_events,
       count(DISTINCT transaction_id) FILTER
         (WHERE event_type='transaction' AND transaction_id IS NOT NULL) AS distinct_transactions,
       count(DISTINCT (event_ts::date)) AS active_days
FROM fact_events
GROUP BY visitor_id;
CREATE UNIQUE INDEX IF NOT EXISTS ux_customer_summary_visitor
  ON mart_customer_summary(visitor_id);

DROP MATERIALIZED VIEW IF EXISTS mart_category_performance;
-- The source category tree is not yet joined to event items in the current
-- warehouse model. This view intentionally reports item-level performance
-- and is named separately to avoid implying category attribution.
CREATE MATERIALIZED VIEW mart_item_engagement AS
SELECT item_id,
       count(*) FILTER (WHERE event_type='view') AS views,
       count(*) FILTER (WHERE event_type='addtocart') AS cart_events,
       count(*) FILTER (WHERE event_type='transaction') AS purchase_events,
       count(DISTINCT visitor_id) AS unique_visitors,
       round(100.0 * count(*) FILTER (WHERE event_type='addtocart')
         / nullif(count(*) FILTER (WHERE event_type='view'),0),2) AS view_to_cart_pct
FROM fact_events
WHERE item_id IS NOT NULL
GROUP BY item_id;
CREATE UNIQUE INDEX IF NOT EXISTS ux_item_engagement_item
  ON mart_item_engagement(item_id);
