"""
Data Formats Demo Script
Demonstrates CSV, JSON, and Parquet file handling with performance comparison.
"""

import pandas as pd
import json
import time
import os
import random

# Create output directory
os.makedirs('data', exist_ok=True)


def create_sample_data(n_rows: int = 100000) -> pd.DataFrame:
    """Generate sample dataset for format comparison.
    
    Args:
        n_rows: Number of rows to generate
        
    Returns:
        DataFrame with sample data
    """
    random.seed(42)  # For reproducibility
    
    data = {
        'id': range(n_rows),
        'name': [f'User_{i}' for i in range(n_rows)],
        'age': [random.randint(18, 80) for _ in range(n_rows)],
        'salary': [round(random.uniform(30000, 150000), 2) for _ in range(n_rows)],
        'department': [random.choice(['Engineering', 'Sales', 'Marketing', 'HR', 'Finance']) 
                      for _ in range(n_rows)],
        'active': [random.choice([True, False]) for _ in range(n_rows)],
        'start_date': pd.date_range('2020-01-01', periods=n_rows, freq='h')[:n_rows]
    }
    return pd.DataFrame(data)


def write_formats(df: pd.DataFrame) -> dict:
    """Write DataFrame to different formats and measure performance.
    
    Args:
        df: DataFrame to write
        
    Returns:
        Dictionary with timing and size results
    """
    results = {}
    
    # CSV
    start = time.time()
    df.to_csv('data/sample.csv', index=False)
    results['csv'] = {
        'write_time': time.time() - start,
        'size_mb': os.path.getsize('data/sample.csv') / 1024 / 1024
    }
    
    # JSON (line-delimited)
    start = time.time()
    df.to_json('data/sample.json', orient='records', lines=True, date_format='iso')
    results['json'] = {
        'write_time': time.time() - start,
        'size_mb': os.path.getsize('data/sample.json') / 1024 / 1024
    }
    
    # Parquet
    start = time.time()
    df.to_parquet('data/sample.parquet', index=False)
    results['parquet'] = {
        'write_time': time.time() - start,
        'size_mb': os.path.getsize('data/sample.parquet') / 1024 / 1024
    }
    
    return results


def read_formats() -> dict:
    """Read files from different formats and measure performance.
    
    Returns:
        Dictionary with timing results
    """
    results = {}
    
    # CSV
    start = time.time()
    df_csv = pd.read_csv('data/sample.csv')
    results['csv'] = {'read_time': time.time() - start, 'rows': len(df_csv)}
    
    # JSON
    start = time.time()
    df_json = pd.read_json('data/sample.json', lines=True)
    results['json'] = {'read_time': time.time() - start, 'rows': len(df_json)}
    
    # Parquet
    start = time.time()
    df_parquet = pd.read_parquet('data/sample.parquet')
    results['parquet'] = {'read_time': time.time() - start, 'rows': len(df_parquet)}
    
    return results


def selective_read_comparison():
    """Demonstrate column-selective reading advantage of Parquet."""
    columns = ['name', 'salary']
    
    # Parquet - reads only specified columns
    start = time.time()
    df_parquet = pd.read_parquet('data/sample.parquet', columns=columns)
    parquet_time = time.time() - start
    
    # CSV - must read all columns, then select
    start = time.time()
    df_csv = pd.read_csv('data/sample.csv', usecols=columns)
    csv_time = time.time() - start
    
    print(f"\nSelective Read (2 columns only):")
    print(f"  Parquet: {parquet_time:.4f}s")
    print(f"  CSV:     {csv_time:.4f}s")
    print(f"  Speedup: {csv_time/parquet_time:.1f}x faster with Parquet")


def inspect_parquet_metadata():
    """Show Parquet metadata and schema."""
    try:
        import pyarrow.parquet as pq
        
        parquet_file = pq.ParquetFile('data/sample.parquet')
        
        print("\nParquet File Metadata:")
        print(f"  Rows: {parquet_file.metadata.num_rows:,}")
        print(f"  Row Groups: {parquet_file.metadata.num_row_groups}")
        print(f"  Columns: {parquet_file.metadata.num_columns}")
        
        print("\nParquet Schema:")
        for field in parquet_file.schema_arrow:
            print(f"  {field.name}: {field.type}")
            
    except ImportError:
        print("\nInstall pyarrow for metadata inspection: pip install pyarrow")


def main():
    """Run the complete demo."""
    print("=" * 60)
    print("DATA FORMATS COMPARISON DEMO")
    print("=" * 60)
    
    # Create data
    print("\n[1] Creating sample data...")
    df = create_sample_data(100000)
    print(f"    Created {len(df):,} rows, {len(df.columns)} columns")
    print(f"\n    Sample:\n{df.head()}")
    
    # Write to formats
    print("\n[2] Writing to different formats...")
    write_results = write_formats(df)
    
    print("\n    Write Results:")
    for fmt, stats in write_results.items():
        print(f"    {fmt.upper():8} - Time: {stats['write_time']:.2f}s, Size: {stats['size_mb']:.2f} MB")
    
    # Read from formats
    print("\n[3] Reading from different formats...")
    read_results = read_formats()
    
    print("\n    Read Results:")
    for fmt, stats in read_results.items():
        print(f"    {fmt.upper():8} - Time: {stats['read_time']:.2f}s, Rows: {stats['rows']:,}")
    
    # Selective reading
    print("\n[4] Selective column reading...")
    selective_read_comparison()
    
    # Parquet metadata
    print("\n[5] Inspecting Parquet metadata...")
    inspect_parquet_metadata()
    
    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print("\nFile Size Comparison:")
    parquet_size = write_results['parquet']['size_mb']
    for fmt, stats in write_results.items():
        ratio = stats['size_mb'] / parquet_size
        print(f"  {fmt.upper():8}: {stats['size_mb']:.2f} MB ({ratio:.1f}x vs Parquet)")
    
    print("\nRecommendations:")
    print("  - CSV:     Simple exports, human-readable, universal compatibility")
    print("  - JSON:    APIs, logs, nested/semi-structured data")
    print("  - Parquet: Analytics, data lakes, cloud warehouses (BigQuery, Spark)")


if __name__ == "__main__":
    main()
