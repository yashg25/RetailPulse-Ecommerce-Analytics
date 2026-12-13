# RetailPulse implementation status

## Uploaded source package
The repository contains the initial Python/PostgreSQL/Streamlit starter plus additional customer cohort, product-driver, and alert-generation modules.

## Important data limitations
- Retailrocket event data records behavioral events and transaction identifiers, not dependable order values.
- Do not report revenue, GMV, AOV, profit, or monetary conversion value from this dataset.
- The current warehouse fact table does not yet join item properties or category IDs to event rows. Item-level driver analysis is available; category attribution requires a validated item-to-category mapping.
- Session identifiers are inferred from a 30-minute visitor inactivity gap, not supplied by the source.
- Cohort activity retention is not the same as repeat-purchase retention.

## Execution status
These additions are uploaded as source code and SQL. They have intentionally not been executed or tested, per the project owner's instruction. Treat them as implementation files pending environment setup, dataset loading, and validation.

## Remaining environment-dependent steps
1. Download and extract the Retailrocket CSV files into `data/raw/`.
2. Create a PostgreSQL database and set `DATABASE_URL` in a local `.env` file.
3. Install dependencies from `requirements.txt`.
4. Run the ingestion and warehouse pipeline.
5. Execute the optional customer analytics SQL after the base schema and fact table are populated.
6. Run the Streamlit dashboard and resolve any environment-specific issues.
