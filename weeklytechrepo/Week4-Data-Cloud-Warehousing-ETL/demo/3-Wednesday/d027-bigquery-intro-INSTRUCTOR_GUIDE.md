# Demo: BigQuery Introduction

## Demo Type: Hybrid (Conceptual + Implementation)

This demo introduces BigQuery through hands-on dataset creation, data loading, and basic querying.

## Learning Objectives

- Understand BigQuery architecture
- Create datasets and tables
- Load data from various sources
- Run basic analytical queries

## Prerequisites

- GCP project with BigQuery enabled
- Sample data files (provided)
- BigQuery console access

## Time Estimate

35-40 minutes

---

## Phase 1: The Concept (BigQuery Architecture)

**Time:** 10 mins

### BigQuery Architecture Diagram

Display or draw:

```
                    +------------------+
                    |   BigQuery UI    |
                    |   (Console/CLI)  |
                    +--------+---------+
                             |
                    +--------v---------+
                    |   Dremel Engine  |
                    |  (Query Engine)  |
                    +--------+---------+
                             |
           +-----------------+------------------+
           |                 |                  |
    +------v------+   +------v------+    +------v------+
    |   Colossus  |   |   Colossus  |    |   Colossus  |
    |  (Storage)  |   |  (Storage)  |    |  (Storage)  |
    +-------------+   +-------------+    +-------------+
```

**Key Points:**

1. "Dremel is the query engine - massively parallel"
2. "Colossus is distributed storage - petabyte scale"
3. "Compute and storage are separated - that's why it's serverless"

### BigQuery Object Hierarchy

```
Project (Billing boundary)
    |
    +-- Dataset (Schema/Namespace)
          |
          +-- Table (Native - stored in BigQuery)
          +-- View (Virtual table - SQL definition)
          +-- External Table (Points to Cloud Storage)
          +-- Materialized View (Cached query result)
```

**Discussion:** "Datasets are like schemas in PostgreSQL. They control access and organize tables."

---

## Phase 2: Live Demo (BigQuery Console)

**Time:** 25-30 mins

### Step 1: Create a Dataset

Navigate to BigQuery and create:

```sql
-- Create dataset for our demos
CREATE SCHEMA IF NOT EXISTS `your-project.retail_analytics`
OPTIONS (
  description = 'Sample retail data for Week 4 demos',
  location = 'US'
);
```

Or via UI: Click project > Create dataset

### Step 2: Create Tables

```sql
-- Create customers table
CREATE TABLE `retail_analytics.customers` (
  customer_id INT64 NOT NULL,
  first_name STRING,
  last_name STRING,
  email STRING,
  city STRING,
  state STRING,
  signup_date DATE,
  loyalty_tier STRING
);

-- Create products table
CREATE TABLE `retail_analytics.products` (
  product_id INT64 NOT NULL,
  product_name STRING,
  category STRING,
  subcategory STRING,
  unit_price NUMERIC,
  cost NUMERIC
);

-- Create orders table (partitioned)
CREATE TABLE `retail_analytics.orders` (
  order_id INT64 NOT NULL,
  customer_id INT64,
  order_date DATE,
  total_amount NUMERIC,
  status STRING
)
PARTITION BY order_date
CLUSTER BY customer_id;
```

**Explain partitioning:** "We partition by date because most queries filter by time range. This reduces data scanned."

### Step 3: Insert Sample Data

```sql
-- Insert sample customers
INSERT INTO `retail_analytics.customers` VALUES
(1, 'John', 'Smith', 'john@email.com', 'New York', 'NY', '2023-01-15', 'Gold'),
(2, 'Sarah', 'Johnson', 'sarah@email.com', 'Los Angeles', 'CA', '2023-02-20', 'Silver'),
(3, 'Mike', 'Williams', 'mike@email.com', 'Chicago', 'IL', '2023-03-10', 'Bronze'),
(4, 'Emily', 'Brown', 'emily@email.com', 'Houston', 'TX', '2023-04-05', 'Gold'),
(5, 'David', 'Davis', 'david@email.com', 'Phoenix', 'AZ', '2023-05-12', 'Silver');

-- Insert sample products
INSERT INTO `retail_analytics.products` VALUES
(101, 'Laptop Pro', 'Electronics', 'Computers', 1299.99, 900.00),
(102, 'Wireless Mouse', 'Electronics', 'Accessories', 49.99, 25.00),
(103, 'Office Chair', 'Furniture', 'Seating', 299.99, 150.00),
(104, 'Standing Desk', 'Furniture', 'Desks', 599.99, 350.00),
(105, 'Monitor 27"', 'Electronics', 'Displays', 399.99, 250.00);

-- Insert sample orders
INSERT INTO `retail_analytics.orders` VALUES
(1001, 1, '2024-01-15', 1349.98, 'Delivered'),
(1002, 2, '2024-01-16', 299.99, 'Delivered'),
(1003, 3, '2024-01-17', 649.98, 'Shipped'),
(1004, 1, '2024-01-18', 49.99, 'Delivered'),
(1005, 4, '2024-01-19', 899.98, 'Processing'),
(1006, 5, '2024-01-20', 1699.98, 'Delivered'),
(1007, 2, '2024-01-21', 599.99, 'Shipped');
```

### Step 4: Basic Queries

```sql
-- Simple SELECT
SELECT * FROM `retail_analytics.customers`;

-- Filtering
SELECT first_name, last_name, city
FROM `retail_analytics.customers`
WHERE state = 'CA';

-- Aggregation
SELECT 
  loyalty_tier,
  COUNT(*) as customer_count
FROM `retail_analytics.customers`
GROUP BY loyalty_tier
ORDER BY customer_count DESC;

-- Join example
SELECT 
  c.first_name,
  c.last_name,
  o.order_date,
  o.total_amount
FROM `retail_analytics.orders` o
JOIN `retail_analytics.customers` c ON o.customer_id = c.customer_id
ORDER BY o.order_date DESC;
```

### Step 5: Show Execution Details

After running a query:

1. Click "Execution details" tab
2. Point out:
   - Bytes processed
   - Slot time consumed
   - Stages of execution

**Explain:** "Slots are BigQuery's unit of compute. The more slots, the faster the query."

### Step 6: Loading Data from Cloud Storage

```sql
-- Create external table pointing to GCS
CREATE EXTERNAL TABLE `retail_analytics.external_sales`
OPTIONS (
  format = 'CSV',
  uris = ['gs://cloud-samples-data/bigquery/us-states/us-states.csv'],
  skip_leading_rows = 1
);

-- Or load into native table
LOAD DATA INTO `retail_analytics.sales_native`
FROM FILES (
  format = 'CSV',
  uris = ['gs://your-bucket/sales/*.csv']
);
```

---

## Wrap-Up

**Time:** 5 mins

1. "We created a dataset, tables, and loaded data"
2. "Tomorrow we'll explore advanced querying - window functions, CTEs, complex types"
3. "The partition we created will help optimize time-based queries"

## Instructor Notes

- Have the DDL statements ready to paste
- If students want to follow along, share the INSERT statements
- Point out the query validator before running (dry run)
- Show the "Format" button for auto-formatting SQL
- Mention that public datasets are great for practice

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Permission denied | Check IAM permissions for BigQuery |
| Dataset not found | Verify project ID in table reference |
| Quota exceeded | Use smaller datasets or request quota increase |
