# Demo: Implementing SCD Type 2

## Demo Type: Implementation (Code/SQL)

This demo implements Slowly Changing Dimension Type 2 in BigQuery, showing how to track historical changes to dimension attributes.

## Learning Objectives

- Understand SCD Type 2 structure
- Implement SCD Type 2 using MERGE
- Query point-in-time data
- Handle dimension updates correctly

## Prerequisites

- Dimensional modeling concepts from previous demo
- Understanding of surrogate keys
- BigQuery access

## Time Estimate

30-35 minutes

---

## Phase 1: The Concept

**Time:** 10 mins

### SCD Type 2 Overview

Display or draw:

```
BEFORE update (John lives in New York):
+------+------+------+------------+------------+----------+
| S_KEY| C_ID | Name | City       | Eff_From   | Eff_To   |Is_Current|
+------+------+------+------------+------------+----------+
| 1    | C001 | John | New York   | 2020-01-01 | 9999-12-31| TRUE   |
+------+------+------+------------+------------+----------+

AFTER update (John moves to Chicago):
+------+------+------+------------+------------+----------+
| S_KEY| C_ID | Name | City       | Eff_From   | Eff_To   |Is_Current|
+------+------+------+------------+------------+----------+
| 1    | C001 | John | New York   | 2020-01-01 | 2024-01-14| FALSE  |
| 2    | C001 | John | Chicago    | 2024-01-15 | 9999-12-31| TRUE   |
+------+------+------+------------+------------+----------+
```

**Key Points:**

1. "We never delete or update in place"
2. "Old record gets end-dated"
3. "New record gets inserted with new surrogate key"
4. "is_current flag makes current lookups fast"

### Point-in-Time Queries

```
Q: Where did John live on 2023-06-15?
A: Look for record where 2023-06-15 BETWEEN effective_from AND effective_to
   = New York
```

---

## Phase 2: Implementation

**Time:** 20-25 mins

### Step 1: Create SCD Type 2 Dimension Table

```sql
-- Create customer dimension with SCD Type 2 columns
CREATE OR REPLACE TABLE `retail_dwh.dim_customer_scd2` (
  customer_key INT64,           -- Surrogate key
  customer_id STRING,           -- Natural/business key
  first_name STRING,
  last_name STRING,
  email STRING,
  city STRING,                  -- SCD Type 2 attribute
  state STRING,                 -- SCD Type 2 attribute
  loyalty_tier STRING,          -- SCD Type 2 attribute
  effective_from DATE,
  effective_to DATE,
  is_current BOOL
);

-- Insert initial data
INSERT INTO `retail_dwh.dim_customer_scd2`
SELECT
  ROW_NUMBER() OVER (ORDER BY customer_id) AS customer_key,
  CAST(customer_id AS STRING) AS customer_id,
  first_name,
  last_name,
  email,
  city,
  state,
  loyalty_tier,
  signup_date AS effective_from,
  DATE '9999-12-31' AS effective_to,
  TRUE AS is_current
FROM `retail_analytics.customers`;
```

### Step 2: View Current State

```sql
SELECT * FROM `retail_dwh.dim_customer_scd2`
WHERE is_current = TRUE
ORDER BY customer_key;
```

### Step 3: Create Staging Table with Updates

```sql
-- Simulate incoming updates
CREATE OR REPLACE TABLE `retail_dwh.stg_customer_updates` AS
SELECT 
  '1' AS customer_id,       -- John moves to Chicago
  'John' AS first_name,
  'Smith' AS last_name,
  'john@newemail.com' AS email,  -- Email also changed
  'Chicago' AS city,
  'IL' AS state,
  'Platinum' AS loyalty_tier     -- Upgraded tier
UNION ALL
SELECT 
  '3' AS customer_id,       -- Mike stays same - no change
  'Mike' AS first_name,
  'Williams' AS last_name,
  'mike@email.com' AS email,
  'Chicago' AS city,
  'IL' AS state,
  'Bronze' AS loyalty_tier
UNION ALL
SELECT 
  '6' AS customer_id,       -- New customer
  'Alice' AS first_name,
  'Green' AS last_name,
  'alice@email.com' AS email,
  'Seattle' AS city,
  'WA' AS state,
  'Bronze' AS loyalty_tier;
```

### Step 4: Implement SCD Type 2 MERGE

```sql
-- SCD Type 2 MERGE pattern
MERGE `retail_dwh.dim_customer_scd2` AS target
USING (
  -- Detect changes by comparing with current records
  SELECT 
    s.customer_id,
    s.first_name,
    s.last_name,
    s.email,
    s.city,
    s.state,
    s.loyalty_tier,
    t.customer_key AS existing_key,
    -- Detect if any SCD2 attribute changed
    CASE WHEN t.customer_id IS NULL THEN 'INSERT'
         WHEN s.city != t.city 
           OR s.state != t.state 
           OR s.loyalty_tier != t.loyalty_tier 
         THEN 'UPDATE'
         ELSE 'NO_CHANGE'
    END AS action
  FROM `retail_dwh.stg_customer_updates` s
  LEFT JOIN `retail_dwh.dim_customer_scd2` t 
    ON s.customer_id = t.customer_id 
    AND t.is_current = TRUE
) AS source
ON target.customer_id = source.customer_id AND target.is_current = TRUE

-- When matched and changed: expire the current record
WHEN MATCHED AND source.action = 'UPDATE' THEN
  UPDATE SET 
    effective_to = DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY),
    is_current = FALSE

-- New customers: insert directly handled separately
WHEN NOT MATCHED BY TARGET AND source.action = 'INSERT' THEN
  INSERT (customer_key, customer_id, first_name, last_name, email, 
          city, state, loyalty_tier, effective_from, effective_to, is_current)
  VALUES (
    (SELECT COALESCE(MAX(customer_key), 0) + 1 FROM `retail_dwh.dim_customer_scd2`),
    source.customer_id, source.first_name, source.last_name, source.email,
    source.city, source.state, source.loyalty_tier,
    CURRENT_DATE(), DATE '9999-12-31', TRUE
  );
```

### Step 5: Insert New Versions for Updated Records

```sql
-- Insert new current versions for updated customers
INSERT INTO `retail_dwh.dim_customer_scd2`
SELECT
  (SELECT MAX(customer_key) + ROW_NUMBER() OVER () FROM `retail_dwh.dim_customer_scd2`) AS customer_key,
  s.customer_id,
  s.first_name,
  s.last_name,
  s.email,
  s.city,
  s.state,
  s.loyalty_tier,
  CURRENT_DATE() AS effective_from,
  DATE '9999-12-31' AS effective_to,
  TRUE AS is_current
FROM `retail_dwh.stg_customer_updates` s
JOIN `retail_dwh.dim_customer_scd2` t 
  ON s.customer_id = t.customer_id 
WHERE t.is_current = FALSE 
  AND t.effective_to = DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY)
  AND (s.city != t.city OR s.state != t.state OR s.loyalty_tier != t.loyalty_tier);
```

### Step 6: Verify Results

```sql
-- See all versions for customer 1
SELECT *
FROM `retail_dwh.dim_customer_scd2`
WHERE customer_id = '1'
ORDER BY effective_from;

-- Current state only
SELECT *
FROM `retail_dwh.dim_customer_scd2`
WHERE is_current = TRUE
ORDER BY customer_key;
```

### Step 7: Point-in-Time Query

```sql
-- What was each customer's city on 2023-06-15?
SELECT 
  customer_id,
  first_name,
  last_name,
  city,
  state
FROM `retail_dwh.dim_customer_scd2`
WHERE DATE '2023-06-15' BETWEEN effective_from AND effective_to;
```

---

## Wrap-Up

**Time:** 5 mins

### Key Takeaways

1. SCD Type 2 preserves full history
2. End-date current record, insert new version
3. Point-in-time queries use date range filter
4. is_current flag optimizes current-state queries

### When to Use SCD Type 2

- Regulatory/compliance requirements
- Historical trend analysis
- Accurate point-in-time reporting
- Audit trail requirements

## Instructor Notes

- Walk through the MERGE statement carefully
- Show the before/after state
- Discuss the trade-off: more storage, more complexity
- Mention SCD Type 1 (overwrite) for non-critical attributes

## Files Created

- `demo/4-Thursday/code/scd_type2_implementation.sql`
