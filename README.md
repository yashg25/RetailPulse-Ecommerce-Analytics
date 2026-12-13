# RetailPulse — E-commerce BI & Early Warning System

RetailPulse is an end-to-end portfolio project for analyzing e-commerce clickstream behavior with **Python, PostgreSQL, SQL, and Streamlit**. It loads the Retailrocket dataset, builds a sessionized event warehouse, calculates business KPIs, flags unusual movements, and produces an Excel report.

> **Dataset limitation:** Retailrocket's event data does not provide dependable item prices or order values. This project focuses on traffic, engagement, funnel, transaction-activity, and customer behavior. It does not claim revenue, GMV, AOV, profit, or monetary conversion metrics.

## Capabilities

- CSV ingestion into PostgreSQL staging tables.
- Warehouse transformation and inferred sessions using a 30-minute inactivity rule.
- Daily visitor, session, view, cart, and transaction-activity KPIs.
- Session-level view → cart → transaction funnel proxy.
- Product engagement and purchase-event summaries.
- Monthly customer activity cohorts and repeat-purchaser summary.
- Product-level period-over-period driver analysis.
- Rolling-baseline anomaly screening and business alert messages.
- Streamlit dashboard and Excel weekly report.

## Repository structure

- data/raw — downloaded source CSVs (not committed)
- data/processed — local profiling outputs (not committed)
- data/reports — generated Excel reports (not committed)
- dashboard/app.py — Streamlit dashboard
- docs — data dictionary, methodology, implementation status
- sql — PostgreSQL schema and analytics
- src — ingestion, transformations, analytics, monitoring, reporting
- tests — starter unit tests

## Dataset

Download the Retailrocket e-commerce dataset from Kaggle:
https://www.kaggle.com/datasets/retailrocket/ecommerce-dataset

Extract events.csv and category_tree.csv into data/raw/. The dataset also includes item_properties_part1.csv and item_properties_part2.csv; these are not yet integrated into the event warehouse. Raw data is intentionally excluded from Git.

## Local setup (Windows PowerShell)

1. Install Python 3.10+ and PostgreSQL.
2. Clone the repository and enter the folder.
3. Create and activate a virtual environment, then install dependencies:

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    pip install -r requirements.txt

4. Create a PostgreSQL database named retailpulse.
5. Copy .env.example to .env and update the connection string:

    DATABASE_URL=postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/retailpulse
    DATA_DIR=data/raw

Do not commit .env or share database passwords.

6. Download and extract the dataset into data/raw/.
7. Profile the event data:

    python -m src.profile_data

8. Run ingestion and warehouse transformations:

    python -m src.run_pipeline

9. Launch the dashboard:

    streamlit run dashboard/app.py

10. Generate the Excel report:

    python -m src.weekly_report

Optional customer analytics SQL: sql/02_customer_analytics.sql. Run after the base pipeline has populated fact_events.

## KPI definitions

| KPI | Definition |
|---|---|
| Active visitors | Distinct visitors with at least one event in the date |
| Active sessions | Distinct visitor/session pairs active in the date |
| Product views | Count of view events |
| Add-to-cart events | Count of addtocart events |
| Purchase events | Count of transaction events |
| Purchasers | Distinct visitors with a transaction event |
| Visitor conversion | Visitors with a transaction event divided by visitors with a view event |
| Session conversion | Sessions with a transaction event divided by sessions with a view event |
| Repeat purchaser rate | Purchasers with more than one distinct transaction ID divided by purchasers with at least one transaction ID |

Funnel stages use event timestamps within inferred sessions. The current session funnel is a directional proxy, not item-level attribution.

## Methodology and caveats

- Timestamps originate as Unix milliseconds and are converted to PostgreSQL timestamps.
- Sessions are inferred per visitor; a new session starts after more than 30 minutes of inactivity.
- Visitor activity cohorts are not the same as purchase-retention cohorts.
- A transaction event or transaction ID is not assumed to equal a known monetary order value.
- Category-tree data is staged, but item-to-category attribution is not yet integrated into the event fact table.
- This is a portfolio implementation and requires environment-specific execution and validation before production use.

## Project status

The repository contains implementation source and setup guidance. The source has been uploaded without end-to-end testing, as requested. See docs/implementation_status.md and docs/next_steps.md.
