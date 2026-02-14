# Demo: GCP Project and BigQuery Setup

## Demo Type: Hybrid (Conceptual + Implementation)

This demo walks through creating a GCP project and setting up BigQuery for hands-on use throughout the week.

## Learning Objectives

- Create and configure a GCP project
- Navigate the BigQuery console
- Understand datasets, tables, and queries
- Run first BigQuery query

## Prerequisites

- GCP account (free tier works)
- Chrome browser recommended
- Students should follow along if possible

## Time Estimate

25-30 minutes

---

## Phase 1: The Concept (Architecture Overview)

**Time:** 5 mins

### GCP Resource Hierarchy

Display or draw:

```
Organization (Company-wide)
    |
    +-- Folder (Department)
          |
          +-- Project (Application/Team)  <-- We work here
                |
                +-- BigQuery Dataset
                |     |
                |     +-- Tables
                |     +-- Views
                |
                +-- Cloud Storage Bucket
                |
                +-- Compute Engine VMs
```

**Key Points:**

1. "A Project is your billing and permission boundary"
2. "Everything we create this week lives in one project"
3. "Datasets are like schemas in traditional databases"

---

## Phase 2: Live Setup (GCP Console)

**Time:** 20-25 mins

### Step 1: Create a New Project

1. Go to <https://console.cloud.google.com>
2. Click the project dropdown (top left)
3. Click "New Project"
4. Configure:
   - **Project Name:** `data-engineering-week4`
   - **Project ID:** Auto-generated (note this down)
   - **Location:** Leave as default

**Instructor Note:** Wait for project creation (~30 seconds)

### Step 2: Enable BigQuery API

1. Navigate to APIs & Services > Library
2. Search for "BigQuery"
3. Click "BigQuery API"
4. Click "Enable" (may already be enabled)

**Explain:** "Most GCP services require API enablement. BigQuery is often pre-enabled."

### Step 3: Navigate to BigQuery

1. Click the hamburger menu (top left)
2. Navigate to BigQuery (under Analytics section)
3. Or use: <https://console.cloud.google.com/bigquery>

### Step 4: Explore the Interface

Walk through the BigQuery console:

```
+------------------+--------------------------------+
|   Explorer       |   Query Editor                 |
|                  |                                |
| - Your Project   |   [Write SQL here]             |
|   - Datasets     |                                |
|                  |   [Run] [Save] [More]          |
| - Public Data    +--------------------------------+
|   - Many datasets|   Query Results                |
|                  |   [Table view of results]      |
+------------------+--------------------------------+
```

**Point out:**

- "Explorer panel shows your datasets"
- "Public datasets are free to query"
- "Query editor is where we write SQL"
- "Results appear below"

### Step 5: Create Your First Dataset

1. Click the three dots next to your project
2. Click "Create dataset"
3. Configure:
   - **Dataset ID:** `analytics`
   - **Location:** `US (multiple regions)`
   - **Default table expiration:** None (or 7 days for temporary)

```sql
-- Or via SQL:
CREATE SCHEMA IF NOT EXISTS `data-engineering-week4.analytics`
OPTIONS (
  location = 'US'
);
```

### Step 6: Run Your First Query

Use the public dataset:

```sql
-- Query the public USA names dataset
SELECT 
  name,
  gender,
  SUM(number) as total_count
FROM `bigquery-public-data.usa_names.usa_1910_2013`
WHERE year >= 2000
GROUP BY name, gender
ORDER BY total_count DESC
LIMIT 20;
```

**Discussion Points:**

1. "Notice the backtick syntax for table names"
2. "Look at processing time and bytes scanned"
3. "This processed millions of rows in seconds"

### Step 7: Examine Query Details

After running:

1. Click "Execution details" tab
2. Show bytes processed
3. Show slot time consumed

**Explain:** "BigQuery charges by bytes scanned, not compute time. That's why SELECT * is expensive."

### Step 8: Save a Query

1. Click "Save" > "Save query"
2. Name it: "Top Names Since 2000"
3. Show how to find saved queries

---

## Wrap-Up

**Time:** 5 mins

1. Confirm all students have a working project
2. Share the project ID they should use
3. Preview: "Tomorrow we'll explore datasets and tables in depth"

## Instructor Notes

- Have a backup project ready in case of account issues
- The free tier includes 1TB of queries per month
- If students hit quota issues, they can use the public sandbox
- Remind about the BigQuery sandbox (no credit card needed, but limited)

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Cannot create project | Check billing is enabled or use sandbox |
| API not enabled | Navigate to APIs & Services > Enable APIs |
| Access denied | Check IAM permissions |
| Query fails | Verify dataset name spelling |
