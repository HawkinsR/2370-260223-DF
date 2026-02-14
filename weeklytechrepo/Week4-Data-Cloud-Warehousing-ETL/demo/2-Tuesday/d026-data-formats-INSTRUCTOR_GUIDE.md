# Demo: Working with Data Formats

## Demo Type: Hybrid (Implementation with Code)

This demo provides hands-on experience working with CSV, JSON, and Parquet files using Python, demonstrating the trade-offs between formats.

## Learning Objectives

- Read and write CSV, JSON, and Parquet files
- Compare file sizes and read performance
- Understand when to use each format
- Use pandas for data format conversion

## Prerequisites

- Python 3.8+ installed
- pandas, pyarrow packages installed
- VS Code or preferred IDE

## Time Estimate

30-35 minutes

---

## Phase 1: The Concept (Format Comparison)

**Time:** 10 mins

### Display Format Comparison

```
+------------+-----------+----------+------------+-------------+
|  Format    | Structure | Schema   | Compression| Best For    |
+------------+-----------+----------+------------+-------------+
|  CSV       | Row-based | None     | Poor       | Simple data |
|  JSON      | Row-based | Flexible | Poor       | APIs, logs  |
|  Parquet   | Columnar  | Embedded | Excellent  | Analytics   |
+------------+-----------+----------+------------+-------------+
```

### Whiteboard: Row vs Columnar Storage

Draw side by side:

```
Row-Based (CSV/JSON):          Columnar (Parquet):
+----+----+----+----+          +----+----+----+----+
| id |name|age |city|          | id | id | id | id |
+----+----+----+----+          +----+----+----+----+
| 1  |Bob | 25 | NY |          |name|name|name|name|
+----+----+----+----+          +----+----+----+----+
| 2  |Sue | 30 | LA |          |age |age |age |age |
+----+----+----+----+          +----+----+----+----+

Query: SELECT name, age        Query: SELECT name, age
Must read entire row           Only reads 2 columns
```

**Discussion:** "Why does this matter for analytics at scale?"

---

## Phase 2: Live Coding

**Time:** 20-25 mins

### Setup

Open `code/data_formats_demo.py` or create new file:

```python
import pandas as pd
import json
import time
import os

# Create sample data
def create_sample_data(n_rows=100000):
    """Generate sample dataset for format comparison."""
    import random
    
    data = {
        'id': range(n_rows),
        'name': [f'User_{i}' for i in range(n_rows)],
        'age': [random.randint(18, 80) for _ in range(n_rows)],
        'salary': [random.uniform(30000, 150000) for _ in range(n_rows)],
        'department': [random.choice(['Engineering', 'Sales', 'Marketing', 'HR']) 
                      for _ in range(n_rows)],
        'active': [random.choice([True, False]) for _ in range(n_rows)]
    }
    return pd.DataFrame(data)

print("Creating sample data...")
df = create_sample_data(100000)
print(f"Created DataFrame with {len(df):,} rows")
print(df.head())
```

### Step 1: Write to Different Formats

```python
# Write to CSV
start = time.time()
df.to_csv('data/sample.csv', index=False)
csv_time = time.time() - start
csv_size = os.path.getsize('data/sample.csv') / 1024 / 1024

print(f"\nCSV Write: {csv_time:.2f}s, Size: {csv_size:.2f} MB")

# Write to JSON (records format)
start = time.time()
df.to_json('data/sample.json', orient='records', lines=True)
json_time = time.time() - start
json_size = os.path.getsize('data/sample.json') / 1024 / 1024

print(f"JSON Write: {json_time:.2f}s, Size: {json_size:.2f} MB")

# Write to Parquet
start = time.time()
df.to_parquet('data/sample.parquet', index=False)
parquet_time = time.time() - start
parquet_size = os.path.getsize('data/sample.parquet') / 1024 / 1024

print(f"Parquet Write: {parquet_time:.2f}s, Size: {parquet_size:.2f} MB")
```

**Expected Output Discussion:**

- "Notice Parquet is significantly smaller"
- "The compression is automatic"
- "Schema is embedded in the Parquet file"

### Step 2: Read Performance Comparison

```python
# Read CSV
start = time.time()
df_csv = pd.read_csv('data/sample.csv')
print(f"\nCSV Read: {time.time() - start:.2f}s")

# Read JSON
start = time.time()
df_json = pd.read_json('data/sample.json', lines=True)
print(f"JSON Read: {time.time() - start:.2f}s")

# Read Parquet
start = time.time()
df_parquet = pd.read_parquet('data/sample.parquet')
print(f"Parquet Read: {time.time() - start:.2f}s")
```

### Step 3: Selective Column Reading (Parquet Advantage)

```python
# Parquet can read specific columns without loading entire file
start = time.time()
df_subset = pd.read_parquet('data/sample.parquet', columns=['name', 'salary'])
print(f"\nParquet Selective Read (2 cols): {time.time() - start:.2f}s")
print(f"Memory: {df_subset.memory_usage(deep=True).sum() / 1024 / 1024:.2f} MB")

# CSV must read everything, then filter
start = time.time()
df_csv_subset = pd.read_csv('data/sample.csv', usecols=['name', 'salary'])
print(f"CSV Selective Read (2 cols): {time.time() - start:.2f}s")
```

**Discussion:** "This is why analytics platforms use Parquet - they only read what they need."

### Step 4: Schema Inspection

```python
# Parquet stores schema metadata
import pyarrow.parquet as pq

parquet_file = pq.ParquetFile('data/sample.parquet')
print("\nParquet Schema:")
print(parquet_file.schema_arrow)

print("\nParquet Metadata:")
print(f"Rows: {parquet_file.metadata.num_rows:,}")
print(f"Row Groups: {parquet_file.metadata.num_row_groups}")
print(f"Columns: {parquet_file.metadata.num_columns}")
```

### Step 5: Summary Comparison

```python
# Print summary table
print("\n" + "="*50)
print("FORMAT COMPARISON SUMMARY")
print("="*50)
print(f"{'Format':<10} {'Size (MB)':<12} {'Write (s)':<12} {'Read (s)':<12}")
print("-"*50)
print(f"{'CSV':<10} {csv_size:<12.2f} {csv_time:<12.2f} {csv_read_time:<12.2f}")
print(f"{'JSON':<10} {json_size:<12.2f} {json_time:<12.2f} {json_read_time:<12.2f}")
print(f"{'Parquet':<10} {parquet_size:<12.2f} {parquet_time:<12.2f} {parquet_read_time:<12.2f}")
```

---

## Wrap-Up

**Time:** 5 mins

### Key Takeaways

1. **CSV:** Simple, universal, but no schema or compression
2. **JSON:** Flexible, good for nested data, but verbose
3. **Parquet:** Efficient, columnar, embedded schema - ideal for analytics

### When to Use Each

| Format | Use When |
|--------|----------|
| CSV | Sharing with non-technical users, simple imports |
| JSON | API responses, logging, semi-structured data |
| Parquet | Data lakes, analytics, BigQuery, Spark |

**Preview:** "Tomorrow we'll see how BigQuery uses columnar storage internally, which is why it's so fast for analytics."

## Files Created

- `demo/2-Tuesday/code/data_formats_demo.py` - Complete demo script
- `demo/2-Tuesday/data/` - Sample files (generated during demo)

## Instructor Notes

- Run the script ahead of time to ensure pyarrow is installed correctly
- Results will vary by machine; focus on relative differences
- If time permits, show compression options for Parquet
- Mention Avro and ORC as alternatives for streaming and Hive respectively
