# Real-Time Sales Dashboard Backend

A real-time analytics backend built using PostgreSQL and Python ETL pipelines.  
Processes streaming sales data, generates live summaries, and supports dashboard visualizations.

## Features
- Real-time materialized view refresh
- Incremental ETL pipeline (Python + PostgreSQL)
- Optimized queries using indexing and partitioning
- Scalable table design for high data volumes

## Tech Stack
- PostgreSQL
- Python (psycopg2)
- CSV-based batch ingestion

## How to Run
1. Import SQL schema:

2. Load sample data:

3. Query summary:

SELECT * FROM sales_summary LIMIT 20;