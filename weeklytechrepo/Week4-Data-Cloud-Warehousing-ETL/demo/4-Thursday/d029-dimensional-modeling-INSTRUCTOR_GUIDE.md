# Demo: Dimensional Modeling - Star Schema Design

## Demo Type: Hybrid (Conceptual + Implementation)

This demo walks through designing a Star Schema for a retail business scenario, from whiteboard to SQL implementation.

## Learning Objectives

- Apply dimensional modeling methodology
- Identify facts and dimensions from business requirements
- Design a complete star schema
- Implement the schema in BigQuery

## Prerequisites

- Understanding of data warehousing concepts
- BigQuery access
- Retail analytics dataset from previous demos

## Time Estimate

40-45 minutes

---

## Phase 1: The Concept (Whiteboard Design)

**Time:** 20 mins

### The Business Scenario

Present to the class:

> "You are the data architect for a retail company. The business wants to analyze:
>
> - Sales by product, region, and time
> - Customer purchasing patterns
> - Store performance metrics"

### Step 1: Identify Facts and Dimensions

Ask the class: "What can we MEASURE? What is CONTEXT?"

**Measures (Facts):**

- Quantity sold
- Revenue
- Discount amount
- Number of transactions

**Context (Dimensions):**

- WHO: Customer
- WHAT: Product
- WHEN: Date/Time
- WHERE: Store/Region
- HOW: Payment method

### Step 2: Define the Grain

Write on board:

> **Grain:** "One row per transaction line item per day"

**Discussion:** "This is the most important decision. Why not aggregate to customer-day?"

### Step 3: Draw the Star Schema

Display or draw:

```
                    +----------------+
                    |   dim_date     |
                    +-------+--------+
                            |
+-------------+     +-------+--------+     +-------------+
| dim_customer|-----|   fact_sales   |-----| dim_product |
+-------------+     +----------------+     +-------------+
                            |
                    +-------+--------+
                    |   dim_store    |
                    +----------------+
```

### Step 4: Detail Each Table

**fact_sales:**

```
- sale_key (SK, PK)
- date_key (FK)
- customer_key (FK)
- product_key (FK)
- store_key (FK)
- quantity (measure)
- unit_price (measure)
- discount_amount (measure)
- total_amount (measure)
```

**dim_date:**

```
- date_key (PK)
- full_date
- day_of_week
- month, quarter, year
- is_weekend
- is_holiday
```

**dim_customer:**

```
- customer_key (SK, PK)
- customer_id (NK)
- first_name, last_name
- email
- city, state, country
- loyalty_tier
- signup_date
```

**dim_product:**

```
- product_key (SK, PK)
- product_id (NK)
- product_name
- category, subcategory
- brand
- unit_cost
```

**dim_store:**

```
- store_key (SK, PK)
- store_id (NK)
- store_name
- city, state, country
- region
- store_type
```

**Discussion Points:**

1. "Why surrogate keys? What if customer_id changes?"
2. "Why is unit_cost in product dimension, not fact?"
3. "What happens when a customer changes address?"

---

## Phase 2: Implementation (BigQuery)

**Time:** 20-25 mins

### Step 1: Create Dimensional Model Dataset

```sql
CREATE SCHEMA IF NOT EXISTS `your-project.retail_dwh`
OPTIONS (
  description = 'Retail Data Warehouse - Star Schema',
  location = 'US'
);
```

### Step 2: Create Date Dimension

```sql
-- Date dimension (generate for 5 years)
CREATE OR REPLACE TABLE `retail_dwh.dim_date` AS
WITH date_range AS (
  SELECT date
  FROM UNNEST(GENERATE_DATE_ARRAY('2020-01-01', '2025-12-31')) AS date
)
SELECT
  FORMAT_DATE('%Y%m%d', date) AS date_key,
  date AS full_date,
  EXTRACT(DAYOFWEEK FROM date) AS day_of_week,
  FORMAT_DATE('%A', date) AS day_name,
  EXTRACT(DAY FROM date) AS day_of_month,
  EXTRACT(WEEK FROM date) AS week_of_year,
  EXTRACT(MONTH FROM date) AS month,
  FORMAT_DATE('%B', date) AS month_name,
  EXTRACT(QUARTER FROM date) AS quarter,
  EXTRACT(YEAR FROM date) AS year,
  CASE WHEN EXTRACT(DAYOFWEEK FROM date) IN (1, 7) THEN TRUE ELSE FALSE END AS is_weekend,
  FALSE AS is_holiday  -- Would need holiday calendar
FROM date_range;
```

**Explain:** "A date dimension is pre-populated. Every fact table will join to it."

### Step 3: Create Customer Dimension

```sql
CREATE OR REPLACE TABLE `retail_dwh.dim_customer` AS
SELECT
  ROW_NUMBER() OVER (ORDER BY customer_id) AS customer_key,
  customer_id,
  first_name,
  last_name,
  email,
  city,
  state,
  'USA' AS country,
  loyalty_tier,
  signup_date,
  CURRENT_TIMESTAMP() AS effective_from,
  TIMESTAMP('9999-12-31') AS effective_to,
  TRUE AS is_current
FROM `retail_analytics.customers`;
```

### Step 4: Create Product Dimension

```sql
CREATE OR REPLACE TABLE `retail_dwh.dim_product` AS
SELECT
  ROW_NUMBER() OVER (ORDER BY product_id) AS product_key,
  product_id,
  product_name,
  category,
  subcategory,
  'Generic' AS brand,
  cost AS unit_cost,
  unit_price AS list_price
FROM `retail_analytics.products`;
```

### Step 5: Create Fact Table

```sql
CREATE OR REPLACE TABLE `retail_dwh.fact_sales` (
  sale_key INT64,
  date_key STRING,
  customer_key INT64,
  product_key INT64,
  order_id INT64,
  quantity INT64,
  unit_price NUMERIC,
  discount_amount NUMERIC,
  total_amount NUMERIC
)
PARTITION BY DATE(PARSE_DATE('%Y%m%d', date_key))
CLUSTER BY customer_key;
```

### Step 6: Sample Analytical Query

```sql
-- Sales by product category and month
SELECT 
  d.year,
  d.month_name,
  p.category,
  COUNT(DISTINCT f.order_id) AS order_count,
  SUM(f.quantity) AS units_sold,
  SUM(f.total_amount) AS revenue
FROM `retail_dwh.fact_sales` f
JOIN `retail_dwh.dim_date` d ON f.date_key = d.date_key
JOIN `retail_dwh.dim_product` p ON f.product_key = p.product_key
GROUP BY d.year, d.month_name, d.month, p.category
ORDER BY d.year, d.month, revenue DESC;
```

---

## Wrap-Up

**Time:** 5 mins

1. "We designed a star schema from business requirements"
2. "Surrogate keys provide flexibility for change"
3. "Date dimension is always pre-populated"
4. "Tomorrow's exercise: design your own star schema"

## Instructor Notes

- Emphasize the business-first approach
- Discuss alternatives (snowflake) and when to use them
- Point out partitioning and clustering choices
- Have students identify additional attributes for dimensions

## Files Created

- `demo/4-Thursday/diagrams/star-schema.mermaid`
- `demo/4-Thursday/code/star_schema_ddl.sql`
