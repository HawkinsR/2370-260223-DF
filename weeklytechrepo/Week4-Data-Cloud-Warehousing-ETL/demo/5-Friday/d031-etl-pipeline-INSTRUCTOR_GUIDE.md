# Demo: Building an ETL Pipeline to BigQuery

## Demo Type: Hybrid (Conceptual + Implementation)

This demo builds a complete ETL pipeline using Python to extract data from files, transform it, and load into BigQuery.

## Learning Objectives

- Implement a simple ETL pipeline
- Use pandas for data transformation
- Load data to BigQuery with Python client
- Apply data quality validation

## Prerequisites

- Python 3.8+ with pandas, google-cloud-bigquery
- GCP project with BigQuery enabled
- Service account credentials (optional for local dev)

## Time Estimate

35-40 minutes

---

## Phase 1: The Concept (Pipeline Architecture)

**Time:** 10 mins

### ETL Pipeline Flow

Display or draw:

```
+----------+     +-------------+     +-----------+     +----------+
|  SOURCE  | --> |   EXTRACT   | --> | TRANSFORM | --> |   LOAD   |
|  (Files) |     | (Read data) |     | (Clean,   |     | (BigQuery)|
+----------+     +-------------+     |  validate)|     +----------+
                                     +-----------+
                                           |
                                     +-----------+
                                     | VALIDATE  |
                                     | (Quality) |
                                     +-----------+
```

### Key Design Principles

Write on board:

1. **Idempotency** - Running twice produces same result
2. **Observability** - Know what happened, when, why
3. **Recoverability** - Handle failures gracefully
4. **Modularity** - Each step is independent

---

## Phase 2: Live Coding

**Time:** 25-30 mins

### Step 1: Project Setup

Create directory structure:

```bash
mkdir etl_demo
cd etl_demo
mkdir data logs
```

### Step 2: Configuration File

Create `config.py`:

```python
"""Configuration for ETL pipeline."""

from dataclasses import dataclass
from typing import Optional

@dataclass
class PipelineConfig:
    """Pipeline configuration."""
    project_id: str = "your-project-id"
    dataset_id: str = "retail_analytics"
    source_path: str = "data/"
    log_path: str = "logs/"
    
    # BigQuery settings
    location: str = "US"
    write_disposition: str = "WRITE_TRUNCATE"  # Full refresh
    
config = PipelineConfig()
```

### Step 3: Extract Module

Create `extract.py`:

```python
"""Extract module - reads data from source files."""

import pandas as pd
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


def extract_csv(file_path: str) -> pd.DataFrame:
    """Extract data from CSV file.
    
    Args:
        file_path: Path to CSV file
        
    Returns:
        DataFrame with raw data
    """
    logger.info(f"Extracting from {file_path}")
    
    df = pd.read_csv(file_path)
    
    logger.info(f"Extracted {len(df)} rows, {len(df.columns)} columns")
    return df


def extract_all_csv(directory: str, pattern: str = "*.csv") -> dict:
    """Extract all CSV files from directory.
    
    Args:
        directory: Source directory
        pattern: File pattern to match
        
    Returns:
        Dictionary of {filename: DataFrame}
    """
    dataframes = {}
    path = Path(directory)
    
    for file in path.glob(pattern):
        df = extract_csv(str(file))
        dataframes[file.stem] = df
        
    logger.info(f"Extracted {len(dataframes)} files")
    return dataframes
```

### Step 4: Transform Module

Create `transform.py`:

```python
"""Transform module - cleans and transforms data."""

import pandas as pd
import logging
from typing import Callable, List

logger = logging.getLogger(__name__)


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Standardize column names to snake_case."""
    df.columns = (df.columns
                  .str.lower()
                  .str.replace(' ', '_')
                  .str.replace('[^a-z0-9_]', '', regex=True))
    return df


def remove_duplicates(df: pd.DataFrame, subset: List[str] = None) -> pd.DataFrame:
    """Remove duplicate rows."""
    before = len(df)
    df = df.drop_duplicates(subset=subset)
    removed = before - len(df)
    if removed > 0:
        logger.warning(f"Removed {removed} duplicate rows")
    return df


def handle_nulls(df: pd.DataFrame, 
                 strategy: str = "drop", 
                 fill_value: any = None) -> pd.DataFrame:
    """Handle null values.
    
    Args:
        df: Input DataFrame
        strategy: 'drop', 'fill', or 'flag'
        fill_value: Value to fill if strategy is 'fill'
    """
    null_counts = df.isnull().sum()
    if null_counts.any():
        logger.info(f"Null values found:\n{null_counts[null_counts > 0]}")
        
    if strategy == "drop":
        return df.dropna()
    elif strategy == "fill":
        return df.fillna(fill_value)
    elif strategy == "flag":
        df["has_nulls"] = df.isnull().any(axis=1)
        return df
    return df


def cast_types(df: pd.DataFrame, type_map: dict) -> pd.DataFrame:
    """Cast columns to specified types.
    
    Args:
        df: Input DataFrame
        type_map: {column_name: dtype}
    """
    for col, dtype in type_map.items():
        if col in df.columns:
            try:
                df[col] = df[col].astype(dtype)
                logger.debug(f"Cast {col} to {dtype}")
            except Exception as e:
                logger.error(f"Failed to cast {col}: {e}")
    return df


def add_metadata(df: pd.DataFrame) -> pd.DataFrame:
    """Add processing metadata columns."""
    df["_loaded_at"] = pd.Timestamp.now()
    df["_source_file"] = "manual_entry"
    return df


def transform_customers(df: pd.DataFrame) -> pd.DataFrame:
    """Customer-specific transformations."""
    df = clean_column_names(df)
    df = remove_duplicates(df, subset=["customer_id"])
    df = handle_nulls(df, strategy="drop")
    
    # Business transformations
    df["full_name"] = df["first_name"] + " " + df["last_name"]
    df["signup_date"] = pd.to_datetime(df["signup_date"])
    
    df = add_metadata(df)
    return df
```

### Step 5: Load Module

Create `load.py`:

```python
"""Load module - writes data to BigQuery."""

import pandas as pd
from google.cloud import bigquery
import logging

logger = logging.getLogger(__name__)


def load_to_bigquery(
    df: pd.DataFrame,
    project_id: str,
    dataset_id: str,
    table_id: str,
    write_disposition: str = "WRITE_TRUNCATE"
) -> int:
    """Load DataFrame to BigQuery table.
    
    Args:
        df: Data to load
        project_id: GCP project ID
        dataset_id: BigQuery dataset
        table_id: Target table name
        write_disposition: WRITE_TRUNCATE, WRITE_APPEND, WRITE_EMPTY
        
    Returns:
        Number of rows loaded
    """
    client = bigquery.Client(project=project_id)
    table_ref = f"{project_id}.{dataset_id}.{table_id}"
    
    job_config = bigquery.LoadJobConfig(
        write_disposition=write_disposition,
        autodetect=True
    )
    
    logger.info(f"Loading {len(df)} rows to {table_ref}")
    
    job = client.load_table_from_dataframe(
        df, table_ref, job_config=job_config
    )
    job.result()  # Wait for completion
    
    logger.info(f"Loaded {job.output_rows} rows")
    return job.output_rows
```

### Step 6: Validation Module

Create `validate.py`:

```python
"""Validation module - data quality checks."""

import pandas as pd
from dataclasses import dataclass
from typing import List
import logging

logger = logging.getLogger(__name__)


@dataclass
class ValidationResult:
    """Result of a validation check."""
    check_name: str
    passed: bool
    message: str
    failed_count: int = 0


def check_not_null(df: pd.DataFrame, columns: List[str]) -> ValidationResult:
    """Check that specified columns have no nulls."""
    for col in columns:
        null_count = df[col].isnull().sum()
        if null_count > 0:
            return ValidationResult(
                check_name="not_null",
                passed=False,
                message=f"Column {col} has {null_count} null values",
                failed_count=null_count
            )
    return ValidationResult("not_null", True, "All columns have no nulls")


def check_unique(df: pd.DataFrame, columns: List[str]) -> ValidationResult:
    """Check that columns form a unique key."""
    duplicates = df.duplicated(subset=columns).sum()
    if duplicates > 0:
        return ValidationResult(
            check_name="unique",
            passed=False,
            message=f"Found {duplicates} duplicate rows",
            failed_count=duplicates
        )
    return ValidationResult("unique", True, "All rows are unique")


def check_row_count(df: pd.DataFrame, min_rows: int) -> ValidationResult:
    """Check minimum row count."""
    if len(df) < min_rows:
        return ValidationResult(
            check_name="row_count",
            passed=False,
            message=f"Only {len(df)} rows, expected at least {min_rows}"
        )
    return ValidationResult("row_count", True, f"Row count OK: {len(df)}")


def run_validations(df: pd.DataFrame, validations: List[callable]) -> bool:
    """Run all validations and return overall result."""
    all_passed = True
    
    for validation in validations:
        result = validation(df)
        if result.passed:
            logger.info(f"PASS: {result.check_name} - {result.message}")
        else:
            logger.error(f"FAIL: {result.check_name} - {result.message}")
            all_passed = False
            
    return all_passed
```

### Step 7: Main Pipeline

Create `pipeline.py`:

```python
"""Main ETL pipeline orchestrator."""

import logging
from datetime import datetime
from extract import extract_csv
from transform import transform_customers
from load import load_to_bigquery
from validate import check_not_null, check_unique, run_validations
from config import config

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'logs/pipeline_{datetime.now():%Y%m%d}.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def run_pipeline(execution_date: str):
    """Execute the ETL pipeline.
    
    Args:
        execution_date: Date to process (YYYY-MM-DD)
    """
    logger.info(f"Starting pipeline for {execution_date}")
    start_time = datetime.now()
    
    try:
        # EXTRACT
        logger.info("=== EXTRACT PHASE ===")
        df_raw = extract_csv(f"{config.source_path}/customers.csv")
        
        # TRANSFORM
        logger.info("=== TRANSFORM PHASE ===")
        df_transformed = transform_customers(df_raw)
        
        # VALIDATE
        logger.info("=== VALIDATE PHASE ===")
        validations = [
            lambda df: check_not_null(df, ["customer_id", "email"]),
            lambda df: check_unique(df, ["customer_id"]),
        ]
        
        if not run_validations(df_transformed, validations):
            raise ValueError("Validation failed!")
        
        # LOAD
        logger.info("=== LOAD PHASE ===")
        rows_loaded = load_to_bigquery(
            df_transformed,
            config.project_id,
            config.dataset_id,
            "customers_etl"
        )
        
        # SUMMARY
        duration = datetime.now() - start_time
        logger.info(f"Pipeline completed in {duration}")
        logger.info(f"Rows loaded: {rows_loaded}")
        
    except Exception as e:
        logger.error(f"Pipeline failed: {e}")
        raise


if __name__ == "__main__":
    import sys
    date = sys.argv[1] if len(sys.argv) > 1 else datetime.now().strftime("%Y-%m-%d")
    run_pipeline(date)
```

### Step 8: Run the Pipeline

```bash
python pipeline.py 2024-01-15
```

---

## Wrap-Up

**Time:** 5 mins

1. "We built a modular, observable ETL pipeline"
2. "Each phase is independent and testable"
3. "Validation catches issues before loading"
4. "Logging enables debugging and monitoring"

### Production Considerations

- Add scheduling (Airflow, Cloud Scheduler)
- Add alerting (email, Slack on failure)
- Add metrics (rows processed, duration)
- Add retry logic for transient failures

## Files Created

- `demo/5-Friday/code/etl_demo/` - Complete pipeline code
