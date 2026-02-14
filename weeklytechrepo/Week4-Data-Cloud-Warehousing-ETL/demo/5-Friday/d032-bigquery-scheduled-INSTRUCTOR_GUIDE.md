# Demo: BigQuery Scheduled Queries and Data Transfers

## Demo Type: Hybrid (Conceptual + Implementation)

This demo shows how to automate data workflows using BigQuery's built-in scheduling features.

## Learning Objectives

- Create and manage scheduled queries
- Set up BigQuery Data Transfer Service
- Monitor scheduled jobs
- Understand scheduling patterns for ELT

## Prerequisites

- BigQuery access with admin permissions
- Sample data from previous demos
- Understanding of ETL concepts

## Time Estimate

25-30 minutes

---

## Phase 1: The Concept (Scheduling Options)

**Time:** 8 mins

### BigQuery Automation Options

Display:

```
+------------------------+------------------+--------------------+
|    Option              |    Best For      |    Cost            |
+------------------------+------------------+--------------------+
| Scheduled Query        | SQL transforms   | Query costs only   |
| Data Transfer Service  | External sources | Free + query costs |
| Cloud Scheduler + API  | Complex logic    | Scheduler fees     |
| Cloud Composer         | Full orchestration| Composer fees     |
+------------------------+------------------+--------------------+
```

### Scheduled Query Architecture

```
+----------------+     +------------------+     +---------------+
| Cloud Scheduler| --> | BigQuery         | --> | Target Table  |
| (cron trigger) |     | (run query)      |     | (results)     |
+----------------+     +------------------+     +---------------+
                              |
                       +------v-------+
                       | Query Logs   |
                       | & Monitoring |
                       +--------------+
```

### Common Scheduling Patterns

| Pattern | Schedule | Use Case |
|---------|----------|----------|
| Daily refresh | 0 6 ** * | Overnight batch jobs |
| Hourly append | 0 ** ** | Near real-time updates |
| Weekly summary | 0 8 ** 1 | Weekly reports |
| Monthly close | 0 6 1 ** | Month-end processing |

---

## Phase 2: Live Demo

**Time:** 15-20 mins

### Step 1: Create a Transformation Query

First, create a query we want to schedule:

```sql
-- Daily sales summary (to be scheduled)
CREATE OR REPLACE TABLE `retail_analytics.daily_sales_summary`
PARTITION BY summary_date
AS
SELECT 
  DATE(order_date) AS summary_date,
  COUNT(DISTINCT customer_id) AS unique_customers,
  COUNT(order_id) AS order_count,
  SUM(total_amount) AS total_revenue,
  AVG(total_amount) AS avg_order_value,
  CURRENT_TIMESTAMP() AS processed_at
FROM `retail_analytics.orders`
GROUP BY DATE(order_date);
```

### Step 2: Create a Scheduled Query (Console)

1. Navigate to BigQuery
2. Write the query you want to schedule:

```sql
-- Incremental daily summary
INSERT INTO `retail_analytics.daily_sales_summary`
SELECT 
  DATE(order_date) AS summary_date,
  COUNT(DISTINCT customer_id) AS unique_customers,
  COUNT(order_id) AS order_count,
  SUM(total_amount) AS total_revenue,
  AVG(total_amount) AS avg_order_value,
  CURRENT_TIMESTAMP() AS processed_at
FROM `retail_analytics.orders`
WHERE DATE(order_date) = DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY)
GROUP BY DATE(order_date);
```

1. Click "Schedule" > "Create new scheduled query"
2. Configure:
   - **Name:** `daily_sales_summary_refresh`
   - **Schedule:** `Every day 06:00`
   - **Region:** `US`
   - **Destination table:** Leave blank (query handles it)

### Step 3: Create Scheduled Query via SQL

```sql
-- Using DDL to create scheduled query (advanced)
-- Note: This requires bq CLI or API

/*
bq query \
  --use_legacy_sql=false \
  --destination_table=retail_analytics.customer_metrics \
  --schedule='every 24 hours' \
  --display_name='Customer Metrics Refresh' \
  'SELECT customer_id, COUNT(*) as order_count FROM orders GROUP BY 1'
*/
```

### Step 4: View Scheduled Queries

1. Navigate to BigQuery > Scheduled Queries (left panel)
2. Click on your scheduled query
3. Show:
   - Configuration details
   - Run history
   - Logs

### Step 5: Parameterized Scheduled Queries

Scheduled queries support special parameters:

```sql
-- Using @run_date parameter (auto-populated)
INSERT INTO `retail_analytics.daily_sales_summary`
SELECT 
  @run_date AS summary_date,
  COUNT(DISTINCT customer_id) AS unique_customers,
  COUNT(order_id) AS order_count,
  SUM(total_amount) AS total_revenue,
  AVG(total_amount) AS avg_order_value,
  CURRENT_TIMESTAMP() AS processed_at
FROM `retail_analytics.orders`
WHERE DATE(order_date) = @run_date
GROUP BY 1;
```

**Explain:** "@run_date is automatically set to the scheduled execution date."

### Step 6: Data Transfer Service Overview

Navigate to BigQuery > Data Transfers

Show available sources:

- Google Ads
- Google Analytics
- YouTube
- Amazon S3 (cross-cloud)
- Cloud Storage
- Other BigQuery datasets (cross-region)

### Step 7: Create Cloud Storage Transfer (Demo)

1. Click "Create Transfer"
2. Select "Cloud Storage"
3. Configure:
   - **Source:** `gs://your-bucket/daily_export/*.csv`
   - **Destination:** `retail_analytics.imported_data`
   - **Schedule:** `Every day 05:00`
   - **File format:** CSV
   - **Write preference:** MIRROR (overwrite)

```sql
-- Alternative: Use LOAD DATA statement in scheduled query
LOAD DATA INTO `retail_analytics.imported_data`
FROM FILES (
  format = 'CSV',
  uris = ['gs://your-bucket/daily_export/*.csv']
);
```

### Step 8: Monitoring and Alerting

Show how to view:

1. Run history
2. Error logs
3. Set up email notifications

```sql
-- Query to check scheduled query status
SELECT
  parent_job_id,
  query,
  state,
  error_result,
  creation_time,
  end_time
FROM `region-us.INFORMATION_SCHEMA.JOBS_BY_PROJECT`
WHERE job_type = 'QUERY'
  AND statement_type = 'SCRIPT'  -- Scheduled queries are scripts
  AND creation_time > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 24 HOUR)
ORDER BY creation_time DESC
LIMIT 10;
```

---

## Wrap-Up

**Time:** 5 mins

### Key Takeaways

1. Scheduled queries: simple, SQL-only automation
2. Data Transfer: external data ingestion
3. Use @run_date for incremental processing
4. Monitor via console or INFORMATION_SCHEMA

### When to Use What

| Need | Solution |
|------|----------|
| Transform data on schedule | Scheduled Query |
| Import from GCS/external | Data Transfer |
| Complex multi-step pipeline | Cloud Composer |
| Trigger on events | Cloud Functions |

### Best Practices

- Schedule during off-peak hours
- Use incremental processing when possible
- Set up failure notifications
- Test queries before scheduling

## Instructor Notes

- Show the console UI step by step
- Demonstrate creating, editing, running manually
- Show the logs when a query fails
- Mention cost implications of frequent schedules

## Files Created

- `demo/5-Friday/code/scheduled_queries.sql` - Sample scheduled queries
