# Demo: BigQuery Advanced Queries

## Demo Type: Implementation (Code/SQL)

This demo showcases advanced BigQuery SQL features including window functions, CTEs, and nested/repeated fields.

## Learning Objectives

- Write window functions for analytics
- Use Common Table Expressions (CTEs)
- Work with ARRAY and STRUCT types
- Apply query optimization techniques

## Prerequisites

- BigQuery setup from previous demo
- Sample data loaded (retail_analytics dataset)
- Access to public datasets

## Time Estimate

30-35 minutes

---

## Phase 1: Quick Concept Review

**Time:** 5 mins

### Query Execution Order

Display:

```
SQL Written Order:        Logical Execution Order:
1. SELECT                 1. FROM
2. FROM                   2. WHERE  
3. WHERE                  3. GROUP BY
4. GROUP BY               4. HAVING
5. HAVING                 5. SELECT
6. ORDER BY               6. ORDER BY
7. LIMIT                  7. LIMIT
```

**Key Point:** "This is why you can't use a SELECT alias in WHERE - it hasn't been processed yet."

### Window Functions vs Aggregations

```
GROUP BY:                          WINDOW FUNCTION:
Collapses rows                     Keeps all rows
+--------+--------+                +--------+--------+-------+
| Region | Total  |                | Region | Sales  | Total |
+--------+--------+                +--------+--------+-------+
| East   | 1000   |                | East   | 300    | 1000  |
| West   | 800    |                | East   | 400    | 1000  |
+--------+--------+                | East   | 300    | 1000  |
                                   | West   | 500    | 800   |
                                   +--------+--------+-------+
```

**Discussion:** "Window functions let you see both the detail AND the aggregate."

---

## Phase 2: Live Coding

**Time:** 25-30 mins

### Step 1: Basic Window Functions

```sql
-- Running total of orders by customer
SELECT 
  customer_id,
  order_date,
  total_amount,
  SUM(total_amount) OVER (
    PARTITION BY customer_id 
    ORDER BY order_date
  ) as running_total
FROM `retail_analytics.orders`
ORDER BY customer_id, order_date;
```

**Explain:** "PARTITION BY is like GROUP BY for the window. ORDER BY defines the running order."

### Step 2: Ranking Functions

```sql
-- Rank customers by total spend
WITH customer_spend AS (
  SELECT 
    customer_id,
    SUM(total_amount) as total_spend
  FROM `retail_analytics.orders`
  GROUP BY customer_id
)
SELECT 
  customer_id,
  total_spend,
  RANK() OVER (ORDER BY total_spend DESC) as spend_rank,
  DENSE_RANK() OVER (ORDER BY total_spend DESC) as dense_rank,
  ROW_NUMBER() OVER (ORDER BY total_spend DESC) as row_num,
  NTILE(4) OVER (ORDER BY total_spend DESC) as quartile
FROM customer_spend;
```

**Explain differences:**

- RANK: Skips numbers after ties (1, 2, 2, 4)
- DENSE_RANK: No gaps (1, 2, 2, 3)
- ROW_NUMBER: Always unique (1, 2, 3, 4)
- NTILE: Divides into N groups

### Step 3: LAG and LEAD

```sql
-- Compare each order to previous order
SELECT 
  customer_id,
  order_date,
  total_amount,
  LAG(total_amount) OVER (
    PARTITION BY customer_id 
    ORDER BY order_date
  ) as prev_order_amount,
  total_amount - LAG(total_amount) OVER (
    PARTITION BY customer_id 
    ORDER BY order_date
  ) as amount_change
FROM `retail_analytics.orders`
ORDER BY customer_id, order_date;
```

### Step 4: Common Table Expressions (CTEs)

```sql
-- Multi-level CTE for customer analysis
WITH 
-- First CTE: Calculate customer totals
customer_totals AS (
  SELECT 
    customer_id,
    COUNT(*) as order_count,
    SUM(total_amount) as total_spend,
    AVG(total_amount) as avg_order_value
  FROM `retail_analytics.orders`
  GROUP BY customer_id
),

-- Second CTE: Add customer info
customer_details AS (
  SELECT 
    t.*,
    c.first_name,
    c.last_name,
    c.loyalty_tier
  FROM customer_totals t
  JOIN `retail_analytics.customers` c ON t.customer_id = c.customer_id
),

-- Third CTE: Add rankings
customer_ranked AS (
  SELECT 
    *,
    RANK() OVER (ORDER BY total_spend DESC) as spend_rank
  FROM customer_details
)

-- Final query
SELECT *
FROM customer_ranked
WHERE spend_rank <= 10
ORDER BY spend_rank;
```

**Discussion:** "CTEs make complex queries readable. Each step builds on the previous."

### Step 5: Working with ARRAYs

```sql
-- Using public dataset with nested data
SELECT 
  repo_name,
  ARRAY_LENGTH(difference) as num_changed_files
FROM `bigquery-public-data.github_repos.commits`
WHERE ARRAY_LENGTH(difference) > 0
LIMIT 10;

-- Unnesting arrays
SELECT 
  repo_name,
  diff.old_path,
  diff.new_path
FROM `bigquery-public-data.github_repos.commits`,
UNNEST(difference) as diff
WHERE repo_name LIKE '%tensorflow%'
LIMIT 10;
```

### Step 6: Working with STRUCTs

```sql
-- Creating a STRUCT
SELECT 
  customer_id,
  STRUCT(
    first_name,
    last_name,
    email
  ) as customer_info,
  STRUCT(
    city,
    state
  ) as location
FROM `retail_analytics.customers`;

-- Accessing STRUCT fields
WITH customer_structs AS (
  SELECT 
    customer_id,
    STRUCT(first_name, last_name) as name,
    STRUCT(city, state) as location
  FROM `retail_analytics.customers`
)
SELECT 
  customer_id,
  name.first_name,
  location.city
FROM customer_structs;
```

### Step 7: Analytical Query Combining Techniques

```sql
-- Complete analysis: Customer segmentation
WITH 
customer_metrics AS (
  SELECT 
    c.customer_id,
    c.first_name,
    c.last_name,
    c.loyalty_tier,
    COUNT(o.order_id) as order_count,
    SUM(o.total_amount) as total_spend,
    AVG(o.total_amount) as avg_order_value,
    MAX(o.order_date) as last_order_date,
    DATE_DIFF(CURRENT_DATE(), MAX(o.order_date), DAY) as days_since_last
  FROM `retail_analytics.customers` c
  LEFT JOIN `retail_analytics.orders` o ON c.customer_id = o.customer_id
  GROUP BY c.customer_id, c.first_name, c.last_name, c.loyalty_tier
),

segmented AS (
  SELECT 
    *,
    CASE 
      WHEN total_spend > 1000 AND days_since_last < 30 THEN 'VIP Active'
      WHEN total_spend > 1000 THEN 'VIP Inactive'
      WHEN order_count > 3 THEN 'Loyal'
      WHEN order_count > 0 THEN 'Occasional'
      ELSE 'New'
    END as segment,
    PERCENT_RANK() OVER (ORDER BY total_spend) as spend_percentile
  FROM customer_metrics
)

SELECT *
FROM segmented
ORDER BY total_spend DESC;
```

---

## Wrap-Up

**Time:** 5 mins

### Key Takeaways

1. Window functions: analytics without losing detail
2. CTEs: readable multi-step queries
3. ARRAY/STRUCT: handle nested data naturally
4. Combine techniques for powerful analysis

### Practice Suggestions

- Try the BigQuery public datasets
- Practice RANK vs DENSE_RANK vs ROW_NUMBER
- Experiment with LEAD/LAG for trend analysis

## Files Created

- `demo/3-Wednesday/code/advanced_queries.sql` - All demo queries

## Instructor Notes

- Run queries step by step, explain each clause
- Show execution details after complex queries
- Compare bytes scanned with and without proper filtering
- Have students try variations of the window functions
