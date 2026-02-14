# Example Solutions: Data Analysis

These are example solutions for the e008 Data Analysis exercise.

---

## Solution: analysis.py

```python
"""Data analysis module using pandas."""

import pandas as pd
from typing import Dict, List, Tuple


def load_data(filepath: str) -> pd.DataFrame:
    """
    Load the orders dataset.
    
    Args:
        filepath: Path to CSV file
        
    Returns:
        Cleaned DataFrame
    """
    df = pd.read_csv(
        filepath,
        parse_dates=['order_date'],
        dtype={'customer_id': str, 'region': str}
    )
    
    # Handle missing values
    df['region'] = df['region'].fillna('Unknown')
    df['quantity'] = df['quantity'].fillna(0).astype(int)
    
    return df


def explore_data(df: pd.DataFrame) -> None:
    """Print basic statistics about the dataset."""
    print("=" * 50)
    print("DATA EXPLORATION")
    print("=" * 50)
    
    print(f"\nShape: {df.shape[0]} rows, {df.shape[1]} columns")
    
    print("\nData Types:")
    print(df.dtypes)
    
    print("\nMissing Values:")
    print(df.isnull().sum())
    
    print("\nNumeric Statistics:")
    print(df.describe())
    
    print(f"\nDate Range: {df['order_date'].min()} to {df['order_date'].max()}")


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean the dataset.
    
    - Remove duplicates
    - Standardize text columns
    - Add calculated columns
    """
    # Remove duplicates
    df = df.drop_duplicates()
    
    # Standardize text
    df['product_name'] = df['product_name'].str.strip().str.title()
    df['category'] = df['category'].str.strip().str.title()
    df['region'] = df['region'].str.strip().str.title()
    
    # Add calculated columns
    df['total_amount'] = df['quantity'] * df['unit_price']
    
    return df


def add_time_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add time-based features."""
    df['day_of_week'] = df['order_date'].dt.dayofweek
    df['month'] = df['order_date'].dt.month
    df['quarter'] = df['order_date'].dt.quarter
    df['is_weekend'] = df['day_of_week'].isin([5, 6])
    
    return df


def sales_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate total sales and order count by category."""
    result = df.groupby('category').agg({
        'total_amount': 'sum',
        'order_id': 'count',
    }).rename(columns={
        'total_amount': 'total_sales',
        'order_id': 'order_count'
    })
    
    result['avg_order_value'] = result['total_sales'] / result['order_count']
    result = result.sort_values('total_sales', ascending=False)
    
    return result.reset_index()


def sales_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate total sales by region."""
    result = df.groupby('region')['total_amount'].sum().reset_index()
    result.columns = ['region', 'total_sales']
    
    total = result['total_sales'].sum()
    result['percentage_of_total'] = (result['total_sales'] / total * 100).round(2)
    
    return result.sort_values('total_sales', ascending=False)


def top_products(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """Find top N products by total sales."""
    result = df.groupby(['product_name', 'category']).agg({
        'total_amount': 'sum',
        'quantity': 'sum'
    }).rename(columns={
        'total_amount': 'total_sales',
        'quantity': 'units_sold'
    })
    
    result = result.sort_values('total_sales', ascending=False).head(n)
    return result.reset_index()


def daily_sales_trend(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate daily sales totals."""
    result = df.groupby('order_date').agg({
        'total_amount': 'sum',
        'order_id': 'count'
    }).rename(columns={
        'total_amount': 'total_sales',
        'order_id': 'order_count'
    })
    
    return result.reset_index()


def customer_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Analyze customer purchasing behavior."""
    # Basic aggregation
    result = df.groupby('customer_id').agg({
        'total_amount': 'sum',
        'order_id': 'count'
    }).rename(columns={
        'total_amount': 'total_spent',
        'order_id': 'order_count'
    })
    
    result['avg_order_value'] = result['total_spent'] / result['order_count']
    
    # Find favorite category for each customer
    favorite = df.groupby(['customer_id', 'category'])['total_amount'].sum()
    favorite = favorite.reset_index()
    idx = favorite.groupby('customer_id')['total_amount'].idxmax()
    favorite_categories = favorite.loc[idx][['customer_id', 'category']]
    favorite_categories.columns = ['customer_id', 'favorite_category']
    
    result = result.reset_index().merge(favorite_categories, on='customer_id')
    
    return result.sort_values('total_spent', ascending=False)


def weekend_vs_weekday(df: pd.DataFrame) -> Dict:
    """Compare weekend vs weekday sales."""
    weekend = df[df['is_weekend']]['total_amount'].sum()
    weekday = df[~df['is_weekend']]['total_amount'].sum()
    total = weekend + weekday
    
    return {
        'weekend_sales': weekend,
        'weekday_sales': weekday,
        'weekend_percentage': round(weekend / total * 100, 2),
        'weekday_percentage': round(weekday / total * 100, 2)
    }
```

---

## Solution: visualizations.py

```python
"""Visualization module using matplotlib."""

import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path


def create_category_bar_chart(category_data: pd.DataFrame, output_path: str) -> None:
    """Create a horizontal bar chart of sales by category."""
    fig, ax = plt.subplots(figsize=(10, 6))
    
    bars = ax.barh(
        category_data['category'],
        category_data['total_sales'],
        color='steelblue'
    )
    
    # Add value labels
    for bar, value in zip(bars, category_data['total_sales']):
        ax.text(
            bar.get_width() + 1000,
            bar.get_y() + bar.get_height()/2,
            f'${value:,.0f}',
            va='center'
        )
    
    ax.set_xlabel('Total Sales ($)')
    ax.set_title('Sales by Category')
    ax.set_xlim(0, category_data['total_sales'].max() * 1.15)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
    print(f"Saved: {output_path}")


def create_regional_pie_chart(region_data: pd.DataFrame, output_path: str) -> None:
    """Create a pie chart showing sales distribution by region."""
    fig, ax = plt.subplots(figsize=(8, 8))
    
    colors = plt.cm.Set3(range(len(region_data)))
    
    wedges, texts, autotexts = ax.pie(
        region_data['total_sales'],
        labels=region_data['region'],
        autopct='%1.1f%%',
        colors=colors,
        explode=[0.02] * len(region_data)
    )
    
    ax.set_title('Sales Distribution by Region')
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
    print(f"Saved: {output_path}")


def create_sales_trend_line(daily_data: pd.DataFrame, output_path: str) -> None:
    """Create a line chart showing daily sales trend."""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Main line
    ax.plot(
        daily_data['order_date'],
        daily_data['total_sales'],
        marker='o',
        linewidth=2,
        color='steelblue',
        label='Daily Sales'
    )
    
    # 7-day moving average
    if len(daily_data) >= 7:
        daily_data['ma7'] = daily_data['total_sales'].rolling(window=7).mean()
        ax.plot(
            daily_data['order_date'],
            daily_data['ma7'],
            linewidth=2,
            color='orange',
            linestyle='--',
            label='7-Day Moving Avg'
        )
    
    ax.set_xlabel('Date')
    ax.set_ylabel('Total Sales ($)')
    ax.set_title('Daily Sales Trend')
    ax.legend()
    ax.tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
    print(f"Saved: {output_path}")


def create_dashboard(df: pd.DataFrame, output_dir: str) -> None:
    """Create a multi-panel dashboard."""
    from analysis import sales_by_category, sales_by_region, daily_sales_trend, top_products
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # 1. Sales by Category (bar)
    cat_data = sales_by_category(df)
    axes[0, 0].barh(cat_data['category'], cat_data['total_sales'], color='steelblue')
    axes[0, 0].set_xlabel('Total Sales ($)')
    axes[0, 0].set_title('Sales by Category')
    
    # 2. Sales by Region (pie)
    reg_data = sales_by_region(df)
    axes[0, 1].pie(
        reg_data['total_sales'],
        labels=reg_data['region'],
        autopct='%1.1f%%',
        colors=plt.cm.Set3(range(len(reg_data)))
    )
    axes[0, 1].set_title('Sales by Region')
    
    # 3. Daily Trend (line)
    daily = daily_sales_trend(df)
    axes[1, 0].plot(
        daily['order_date'],
        daily['total_sales'],
        marker='o',
        color='steelblue'
    )
    axes[1, 0].set_xlabel('Date')
    axes[1, 0].set_ylabel('Sales ($)')
    axes[1, 0].set_title('Daily Sales Trend')
    axes[1, 0].tick_params(axis='x', rotation=45)
    
    # 4. Top Products (horizontal bar)
    top = top_products(df, 5)
    axes[1, 1].barh(top['product_name'], top['total_sales'], color='coral')
    axes[1, 1].set_xlabel('Total Sales ($)')
    axes[1, 1].set_title('Top 5 Products')
    
    plt.suptitle('Sales Analytics Dashboard', fontsize=14, fontweight='bold')
    plt.tight_layout()
    
    output_path = Path(output_dir) / 'dashboard.png'
    plt.savefig(output_path, dpi=150)
    plt.close()
    print(f"Saved: {output_path}")
```

---

## Solution: test_analysis.py

```python
"""Tests for analysis functions."""

import pytest
import pandas as pd
from datetime import datetime
from analysis import (
    clean_data, add_time_features, sales_by_category,
    sales_by_region, top_products, customer_analysis
)


@pytest.fixture
def sample_data():
    """Create sample data for testing."""
    return pd.DataFrame({
        'order_id': [1, 2, 3, 4, 5],
        'customer_id': ['C001', 'C002', 'C001', 'C003', 'C002'],
        'order_date': pd.to_datetime([
            '2024-01-01', '2024-01-02', '2024-01-02',
            '2024-01-06', '2024-01-07'  # Weekend days
        ]),
        'product_name': ['Widget', 'Gadget', 'Widget', 'Gizmo', 'Widget'],
        'category': ['Electronics', 'Electronics', 'Electronics', 'Accessories', 'Electronics'],
        'quantity': [2, 1, 3, 5, 2],
        'unit_price': [10.00, 25.00, 10.00, 5.00, 10.00],
        'region': ['North', 'South', 'North', 'East', 'South']
    })


@pytest.fixture
def processed_data(sample_data):
    """Return cleaned and processed data."""
    df = clean_data(sample_data)
    df = add_time_features(df)
    return df


def test_clean_data_adds_total(sample_data):
    """Test that clean_data adds total_amount column."""
    result = clean_data(sample_data)
    assert 'total_amount' in result.columns
    assert result.loc[0, 'total_amount'] == 20.0  # 2 * 10


def test_clean_data_removes_duplicates(sample_data):
    """Test that clean_data removes duplicate rows."""
    # Add duplicate row
    sample_data = pd.concat([sample_data, sample_data.iloc[[0]]])
    result = clean_data(sample_data)
    assert len(result) == len(sample_data) - 1


def test_add_time_features(processed_data):
    """Test that time features are added correctly."""
    assert 'day_of_week' in processed_data.columns
    assert 'month' in processed_data.columns
    assert 'is_weekend' in processed_data.columns


def test_sales_by_category_calculation(processed_data):
    """Test that category totals are calculated correctly."""
    result = sales_by_category(processed_data)
    
    assert 'category' in result.columns
    assert 'total_sales' in result.columns
    
    # Electronics: 20 + 25 + 30 + 20 = 95
    electronics = result[result['category'] == 'Electronics']['total_sales'].values[0]
    assert electronics == 95.0


def test_sales_by_region_percentages(processed_data):
    """Test that region percentages sum to 100."""
    result = sales_by_region(processed_data)
    total_pct = result['percentage_of_total'].sum()
    assert abs(total_pct - 100.0) < 0.1  # Allow small floating point error


def test_top_products_returns_correct_count(processed_data):
    """Test that top_products returns requested number of items."""
    result = top_products(processed_data, n=2)
    assert len(result) == 2


def test_customer_analysis_has_required_columns(processed_data):
    """Test that customer analysis has all required columns."""
    result = customer_analysis(processed_data)
    
    required = ['customer_id', 'total_spent', 'order_count', 'avg_order_value', 'favorite_category']
    for col in required:
        assert col in result.columns


def test_weekend_detection(processed_data):
    """Test weekend detection is correct."""
    # Jan 6, 2024 is Saturday, Jan 7 is Sunday
    weekend_rows = processed_data[processed_data['is_weekend']]
    assert len(weekend_rows) == 2
```

---

## Solution: main.py

```python
"""Main script to run the complete analysis."""

from pathlib import Path
from analysis import (
    load_data, explore_data, clean_data, add_time_features,
    sales_by_category, sales_by_region, top_products,
    daily_sales_trend, customer_analysis, weekend_vs_weekday
)
from visualizations import (
    create_category_bar_chart, create_regional_pie_chart,
    create_sales_trend_line, create_dashboard
)


def main():
    """Run the complete analysis pipeline."""
    # Setup
    input_file = 'data/orders.csv'
    output_dir = Path('output')
    output_dir.mkdir(exist_ok=True)
    
    print("=" * 50)
    print("E-COMMERCE SALES ANALYSIS")
    print("=" * 50)
    
    # Load and explore
    print("\n1. Loading data...")
    df = load_data(input_file)
    explore_data(df)
    
    # Clean and transform
    print("\n2. Cleaning and transforming...")
    df = clean_data(df)
    df = add_time_features(df)
    
    # Analysis
    print("\n3. Running analysis...")
    
    cat_sales = sales_by_category(df)
    print("\nSales by Category:")
    print(cat_sales.to_string(index=False))
    
    reg_sales = sales_by_region(df)
    print("\nSales by Region:")
    print(reg_sales.to_string(index=False))
    
    top_prods = top_products(df, 5)
    print("\nTop 5 Products:")
    print(top_prods.to_string(index=False))
    
    cust_analysis = customer_analysis(df)
    print("\nTop 5 Customers:")
    print(cust_analysis.head().to_string(index=False))
    
    wk_comparison = weekend_vs_weekday(df)
    print("\nWeekend vs Weekday:")
    print(f"  Weekend: ${wk_comparison['weekend_sales']:,.2f} ({wk_comparison['weekend_percentage']}%)")
    print(f"  Weekday: ${wk_comparison['weekday_sales']:,.2f} ({wk_comparison['weekday_percentage']}%)")
    
    # Visualizations
    print("\n4. Creating visualizations...")
    create_category_bar_chart(cat_sales, output_dir / 'category_sales.png')
    create_regional_pie_chart(reg_sales, output_dir / 'regional_sales.png')
    create_sales_trend_line(daily_sales_trend(df), output_dir / 'daily_trend.png')
    create_dashboard(df, output_dir)
    
    print("\n" + "=" * 50)
    print("Analysis complete! Check the 'output' folder for visualizations.")
    print("=" * 50)


if __name__ == "__main__":
    main()
```

---

## Expected Output

```
$ python main.py
==================================================
E-COMMERCE SALES ANALYSIS
==================================================

1. Loading data...
Shape: 500 rows, 8 columns
...

2. Cleaning and transforming...

3. Running analysis...

Sales by Category:
       category  total_sales  order_count  avg_order_value
    Electronics     45230.50         156           289.94
    Accessories     23150.25         198           116.92

Top 5 Products:
     product_name     category  total_sales  units_sold
       Laptop Pro  Electronics     15234.50          45
   Wireless Mouse  Electronics      8920.00         298

4. Creating visualizations...
Saved: output/category_sales.png
Saved: output/regional_sales.png
Saved: output/daily_trend.png
Saved: output/dashboard.png

==================================================
Analysis complete! Check the 'output' folder for visualizations.
==================================================
```
