# Lab: ELT Pipeline Design and Implementation

## Overview

In this hands-on lab, you will design and implement a complete ELT pipeline that extracts data from source files, loads it into BigQuery, and transforms it using SQL. This lab applies all the ETL/ELT concepts from today's content.

## Learning Objectives

- Design an ELT pipeline architecture
- Implement extraction from multiple source formats
- Load raw data to BigQuery using Python
- Transform data using BigQuery SQL
- Apply data quality checks
- Document the pipeline for operations

## Exercise Mode: Hybrid (Design then Implement)

You will first design the pipeline, then implement key components.

## The Scenario

You are building a data pipeline for a retail analytics platform. The source data arrives daily from three systems:

1. **Orders** (CSV files from the e-commerce platform)
2. **Products** (JSON from the product catalog API)
3. **Customer Segments** (Parquet from the marketing team)

Your pipeline must:

- Load all three sources to a raw layer in BigQuery
- Transform into clean, analytics-ready tables
- Apply data quality checks
- Be idempotent (safe to re-run)

## Part 1: Pipeline Design (45 minutes)

### Task 1.1: Architecture Diagram

Create a diagram showing:

- Data sources
- Extraction method for each source
- Raw tables in BigQuery
- Transformation layer
- Final analytics tables
- Data quality check points

### Task 1.2: Schema Design

Define the schema for each table:

**Raw Layer:**

- `raw.orders` - All columns from CSV as STRING
- `raw.products` - JSON string field
- `raw.customer_segments` - Columns from Parquet

**Clean Layer:**

- `clean.orders` - Typed, validated orders
- `clean.products` - Unnested product data
- `clean.customers` - Customer with segment

**Analytics Layer:**

- `analytics.daily_sales` - Aggregated sales metrics
- `analytics.product_performance` - Product-level metrics

### Task 1.3: Load Strategy

Document for each table:

- Load type (full refresh vs. incremental)
- Partition column
- Clustering columns
- Idempotency approach

## Part 2: Implementation (2 hours)

### Task 2.1: Starter Code Setup

Create the following directory structure:

```
elt_pipeline/
  config/
    pipeline_config.yaml
  extract/
    extract_orders.py
    extract_products.py
  load/
    load_to_bigquery.py
  transform/
    raw_to_clean.sql
    clean_to_analytics.sql
  quality/
    quality_checks.sql
  main.py
  requirements.txt
```

### Task 2.2: Configuration

Create `pipeline_config.yaml`:

```yaml
project_id: your-project-id
dataset_raw: raw
dataset_clean: clean
dataset_analytics: analytics

sources:
  orders:
    type: csv
    path: data/orders/
    pattern: "orders_*.csv"
  products:
    type: json
    path: data/products/
    pattern: "products_*.json"
  segments:
    type: parquet
    path: data/segments/
    pattern: "segments_*.parquet"
```

### Task 2.3: Extraction Script

Implement `extract_orders.py`:

```python
import pandas as pd
from pathlib import Path

def extract_orders(source_path: str, pattern: str) -> pd.DataFrame:
    """Extract orders from CSV files.
    
    Args:
        source_path: Directory containing CSV files
        pattern: Glob pattern for file matching
    
    Returns:
        DataFrame with all orders
    """
    # Your implementation here
    pass
```

Implement similar functions for products and segments.

### Task 2.4: Load Script

Implement `load_to_bigquery.py`:

```python
from google.cloud import bigquery
import pandas as pd

def load_to_raw(
    df: pd.DataFrame, 
    table_id: str, 
    partition_date: str
) -> int:
    """Load DataFrame to raw BigQuery table (idempotent).
    
    Implements delete-then-insert for idempotency.
    
    Args:
        df: Data to load
        table_id: Full table ID (project.dataset.table)
        partition_date: Date partition to replace
    
    Returns:
        Number of rows loaded
    """
    # Your implementation here
    pass
```

### Task 2.5: Transformation SQL

Create `raw_to_clean.sql`:

```sql
-- Transform raw orders to clean orders
CREATE OR REPLACE TABLE `clean.orders` AS
SELECT
    SAFE_CAST(order_id AS INT64) AS order_id,
    SAFE_CAST(customer_id AS INT64) AS customer_id,
    PARSE_DATE('%Y-%m-%d', order_date) AS order_date,
    SAFE_CAST(amount AS FLOAT64) AS amount,
    CURRENT_TIMESTAMP() AS processed_at
FROM `raw.orders`
WHERE order_id IS NOT NULL;

-- Continue for products and customers
```

### Task 2.6: Quality Checks

Create `quality_checks.sql`:

```sql
-- Check: No null order_ids in clean layer
SELECT 'null_order_id' AS check_name,
       COUNTIF(order_id IS NULL) AS failures,
       COUNT(*) AS total
FROM `clean.orders`;

-- Check: Order amounts are positive
SELECT 'negative_amount' AS check_name,
       COUNTIF(amount < 0) AS failures,
       COUNT(*) AS total
FROM `clean.orders`;

-- Add more checks
```

### Task 2.7: Main Orchestrator

Implement `main.py`:

```python
def run_pipeline(execution_date: str):
    """Run the complete ELT pipeline.
    
    Args:
        execution_date: Date to process (YYYY-MM-DD)
    """
    print(f"Starting pipeline for {execution_date}")
    
    # Step 1: Extract
    orders = extract_orders(...)
    products = extract_products(...)
    segments = extract_segments(...)
    
    # Step 2: Load Raw
    load_to_raw(orders, 'raw.orders', execution_date)
    load_to_raw(products, 'raw.products', execution_date)
    load_to_raw(segments, 'raw.segments', execution_date)
    
    # Step 3: Transform (run SQL)
    run_sql_file('transform/raw_to_clean.sql')
    run_sql_file('transform/clean_to_analytics.sql')
    
    # Step 4: Quality Checks
    results = run_sql_file('quality/quality_checks.sql')
    if any(r['failures'] > 0 for r in results):
        raise Exception("Quality checks failed")
    
    print("Pipeline complete")

if __name__ == "__main__":
    import sys
    run_pipeline(sys.argv[1])
```

## Part 3: Documentation (30 minutes)

Create `README.md` for your pipeline:

1. **Pipeline Overview** - What it does, what data it processes
2. **Architecture** - Embed your diagram
3. **Setup Instructions** - How to configure and run
4. **Configuration** - Explain each config option
5. **Monitoring** - What to check, what alerts should exist
6. **Troubleshooting** - Common issues and solutions
7. **Recovery** - How to handle failures

## Definition of Done

- Architecture diagram created
- Schema design documented
- At least 2 extraction scripts implemented
- Load script with idempotency implemented
- Transformation SQL for raw-to-clean layer
- At least 3 quality checks defined
- Main orchestrator connecting all steps
- README documentation complete

## Submission

Submit your `elt_pipeline/` directory with all files.

## Time Estimate

3-4 hours

## Resources

- Written Content: c202-c210 (ETL/ELT Concepts)
- BigQuery Python Client: <https://cloud.google.com/bigquery/docs/reference/libraries>
- Pandas Documentation: <https://pandas.pydata.org/docs/>

## Rubric

| Criteria | Points |
|----------|--------|
| Architecture design | 15 |
| Schema design | 10 |
| Extraction implementation | 15 |
| Load implementation (idempotent) | 20 |
| Transformation SQL | 15 |
| Quality checks | 10 |
| Documentation | 15 |
| **Total** | **100** |
