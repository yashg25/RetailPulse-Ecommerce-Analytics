`events.csv`: timestamp (Unix milliseconds), visitorid (anonymous visitor), event (view/addtocart/transaction), itemid (nullable), transactionid (nullable).

`category_tree.csv`: categoryid and parentid.

Warehouse: `stg_events` preserves source row order; `dim_visitors` stores first/last seen; `fact_events` stores cleaned events and inferred session number; marts store daily KPIs, session funnel and product event counts.
