# Demo: Data Analysis with pandas and matplotlib

## Overview

This demo shows data loading, manipulation with pandas, and visualization with matplotlib. This is a **Hybrid** demo combining data pipeline concepts with implementation.

**Estimated Time:** 35 minutes

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 8 minutes

### Open the Diagram

Open `diagrams/data-pipeline.mermaid` to visualize the data analysis workflow.

### Discussion Points

1. **Data Pipeline:** Load, Clean, Transform, Analyze, Visualize.
2. **DataFrame Structure:** Rows (records) and columns (features).
3. **Aggregation:** Grouping data to find patterns.

### Key Questions for the Class

- "Why do we need to clean data before analysis?"
- "What's the difference between a Series and a DataFrame?"
- "How do visualizations help communicate findings?"

---

## Phase 2: The Code (Live Implementation)

**Time:** 27 minutes

### Step 1: Create Sample Dataset

Create `code/create_sample_data.py`:

```python
"""Create sample sales data for the demo."""

import csv

data = [
    ["date", "product", "category", "quantity", "price", "region"],
    ["2024-01-01", "Widget A", "Electronics", "10", "29.99", "North"],
    ["2024-01-01", "Widget B", "Electronics", "5", "49.99", "South"],
    ["2024-01-02", "Gadget X", "Accessories", "15", "14.99", "North"],
    ["2024-01-02", "Widget A", "Electronics", "8", "29.99", "East"],
    ["2024-01-03", "Gadget Y", "Accessories", "20", "19.99", "West"],
    ["2024-01-03", "Widget B", "Electronics", "12", "49.99", "North"],
    ["2024-01-04", "Widget A", "Electronics", "6", "29.99", "South"],
    ["2024-01-04", "Gadget X", "Accessories", "25", "14.99", "East"],
    ["2024-01-05", "Widget B", "Electronics", "9", "49.99", "West"],
    ["2024-01-05", "Gadget Y", "Accessories", "18", "19.99", "North"],
    ["2024-01-06", "Widget A", "Electronics", "14", "29.99", "East"],
    
    ["2024-01-06", "Gadget X", "Accessories", "22", "14.99", "South"],
    ["2024-01-07", "Widget B", "Electronics", "7", "49.99", "North"],
    ["2024-01-07", "Gadget Y", "Accessories", "16", "19.99", "West"],
]

with open("data/sales.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(data)

print("Created sales.csv")
```

Run it first:

```bash
mkdir -p code/data
python code/create_sample_data.py
```

### Step 2: Loading and Exploring Data

Create `code/data_analysis.py`:

```python
"""Data analysis demonstration with pandas and matplotlib."""

import pandas as pd
import matplotlib.pyplot as plt

# Load the data
print("=== Loading Data ===")
df = pd.read_csv("data/sales.csv")

# Basic exploration
print("\n--- First 5 rows ---")
print(df.head())

print("\n--- Data Info ---")
print(df.info())

print("\n--- Statistical Summary ---")
print(df.describe())

print("\n--- Column Types ---")
print(df.dtypes)
```

### Step 3: Data Cleaning and Transformation

Add to `data_analysis.py`:

```python
# Convert types
print("\n=== Data Cleaning ===")
df["date"] = pd.to_datetime(df["date"])
df["quantity"] = df["quantity"].astype(int)
df["price"] = df["price"].astype(float)

# Add calculated column
df["revenue"] = df["quantity"] * df["price"]

print("\n--- After Transformation ---")
print(df.head())
print(f"\nTotal Revenue: ${df['revenue'].sum():,.2f}")
```

### Step 4: Filtering and Selection

Add to `data_analysis.py`:

```python
print("\n=== Filtering Data ===")

# Filter by condition
electronics = df[df["category"] == "Electronics"]
print(f"\nElectronics orders: {len(electronics)}")

# Multiple conditions
high_value = df[(df["revenue"] > 200) & (df["region"] == "North")]
print(f"\nHigh-value North orders: {len(high_value)}")
print(high_value)

# Using query (alternative syntax)
north_sales = df.query("region == 'North'")
print(f"\nNorth region sales: {len(north_sales)}")
```

### Step 5: Grouping and Aggregation

Add to `data_analysis.py`:

```python
print("\n=== Aggregation ===")

# Group by category
category_summary = df.groupby("category").agg({
    "revenue": ["sum", "mean", "count"],
    "quantity": "sum"
})
print("\n--- Revenue by Category ---")
print(category_summary)

# Group by region
region_summary = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
print("\n--- Revenue by Region ---")
print(region_summary)

# Group by product
product_summary = df.groupby("product").agg({
    "quantity": "sum",
    "revenue": "sum"
}).sort_values("revenue", ascending=False)
print("\n--- Sales by Product ---")
print(product_summary)
```

### Step 6: Creating Visualizations

Add to `data_analysis.py`:

```python
print("\n=== Creating Visualizations ===")

# Set up the figure with subplots
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# 1. Bar chart: Revenue by Region
region_revenue = df.groupby("region")["revenue"].sum()
axes[0, 0].bar(region_revenue.index, region_revenue.values, color="steelblue")
axes[0, 0].set_title("Revenue by Region")
axes[0, 0].set_xlabel("Region")
axes[0, 0].set_ylabel("Revenue ($)")

# 2. Pie chart: Revenue by Category
category_revenue = df.groupby("category")["revenue"].sum()
axes[0, 1].pie(category_revenue.values, labels=category_revenue.index, 
               autopct="%1.1f%%", colors=["lightcoral", "lightskyblue"])
axes[0, 1].set_title("Revenue Distribution by Category")

# 3. Line chart: Daily Revenue Trend
daily_revenue = df.groupby("date")["revenue"].sum()
axes[1, 0].plot(daily_revenue.index, daily_revenue.values, marker="o", color="green")
axes[1, 0].set_title("Daily Revenue Trend")
axes[1, 0].set_xlabel("Date")
axes[1, 0].set_ylabel("Revenue ($)")
axes[1, 0].tick_params(axis="x", rotation=45)

# 4. Horizontal bar: Product Sales
product_qty = df.groupby("product")["quantity"].sum().sort_values()
axes[1, 1].barh(product_qty.index, product_qty.values, color="orchid")
axes[1, 1].set_title("Quantity Sold by Product")
axes[1, 1].set_xlabel("Quantity")

# Adjust layout and save
plt.tight_layout()
plt.savefig("data/sales_analysis.png", dpi=150)
print("Saved: sales_analysis.png")
plt.show()
```

### Step 7: Additional Analysis

Add to `data_analysis.py`:

```python
print("\n=== Additional Analysis ===")

# Top selling day
best_day = df.groupby("date")["revenue"].sum().idxmax()
best_day_revenue = df.groupby("date")["revenue"].sum().max()
print(f"\nBest selling day: {best_day.strftime('%Y-%m-%d')} (${best_day_revenue:,.2f})")

# Top product
top_product = df.groupby("product")["revenue"].sum().idxmax()
print(f"Top product by revenue: {top_product}")

# Average order value
avg_order = df["revenue"].mean()
print(f"Average order value: ${avg_order:,.2f}")

# Export summary to CSV
summary = df.groupby("product").agg({
    "quantity": "sum",
    "revenue": "sum"
}).reset_index()
summary.to_csv("data/product_summary.csv", index=False)
print("\nExported: product_summary.csv")
```

### Step 8: Run Complete Analysis

```bash
python code/data_analysis.py
```

---

## Wrap-Up Discussion

- **Pipeline:** Load, clean, transform, analyze, visualize.
- **pandas:** Powerful for data manipulation and aggregation.
- **matplotlib:** Flexible visualization library.
- **Integration:** These tools work together seamlessly.

## Common Issues to Address

1. Data type mismatches (strings instead of numbers).
2. Missing data handling.
3. Choosing appropriate chart types for data.
