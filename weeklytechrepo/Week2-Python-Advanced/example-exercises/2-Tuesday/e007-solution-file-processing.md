# Example Solutions: File Processing Pipeline

These are example solutions for the e007 File Processing exercise.

---

## Solution: exceptions.py

```python
"""Custom exceptions for file processing."""


class FileProcessingError(Exception):
    """Base exception for file processing errors."""
    
    def __init__(self, message, filename=None):
        self.filename = filename
        super().__init__(message)


class InvalidDataError(FileProcessingError):
    """Raised when data validation fails."""
    
    def __init__(self, message, line_number=None, field=None):
        self.line_number = line_number
        self.field = field
        super().__init__(message)


class MissingFieldError(FileProcessingError):
    """Raised when a required field is missing."""
    
    def __init__(self, field_name, line_number=None):
        self.field_name = field_name
        self.line_number = line_number
        message = f"Missing required field: {field_name}"
        super().__init__(message)
```

---

## Solution: file_reader.py

```python
"""File reading utilities with error handling."""

import csv
from pathlib import Path
from typing import List, Dict

from exceptions import FileProcessingError


def read_csv_file(filepath: str) -> List[Dict]:
    """
    Read a CSV file and return a list of dictionaries.
    
    Handles:
    - FileNotFoundError
    - UnicodeDecodeError (tries utf-8, then latin-1)
    - Empty files
    
    Args:
        filepath: Path to the CSV file
        
    Returns:
        List of dictionaries (one per row)
        
    Raises:
        FileProcessingError: If file cannot be read
    """
    path = Path(filepath)
    
    if not path.exists():
        raise FileProcessingError(
            f"File not found: {filepath}", 
            filename=filepath
        )
    
    # Try UTF-8 first, then fall back to latin-1
    encodings = ['utf-8', 'latin-1']
    
    for encoding in encodings:
        try:
            with open(filepath, 'r', encoding=encoding, newline='') as f:
                # Check for empty file
                content = f.read()
                if not content.strip():
                    return []
                
                # Reset file position and parse CSV
                f.seek(0)
                reader = csv.DictReader(f)
                records = list(reader)
                
                print(f"Successfully read {len(records)} records from {filepath}")
                return records
                
        except UnicodeDecodeError:
            continue
        except csv.Error as e:
            raise FileProcessingError(
                f"CSV parsing error: {e}", 
                filename=filepath
            )
    
    raise FileProcessingError(
        f"Unable to decode file with any supported encoding",
        filename=filepath
    )


def read_file_lines(filepath: str) -> List[str]:
    """
    Read a file line by line.
    
    Args:
        filepath: Path to the file
        
    Returns:
        List of lines
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        raise FileProcessingError(f"File not found: {filepath}")
    except IOError as e:
        raise FileProcessingError(f"IO error reading file: {e}")
```

---

## Solution: validator.py

```python
"""Data validation utilities."""

from datetime import datetime
from typing import List, Dict, Tuple, Any

from exceptions import InvalidDataError, MissingFieldError


REQUIRED_FIELDS = ['date', 'store_id', 'product', 'quantity', 'price']


def validate_date(value: str, line_number: int) -> str:
    """Validate date format YYYY-MM-DD."""
    try:
        datetime.strptime(value, '%Y-%m-%d')
        return value
    except ValueError:
        raise InvalidDataError(
            f"Invalid date format '{value}' (expected YYYY-MM-DD)",
            line_number=line_number,
            field='date'
        )


def validate_positive_int(value: str, field: str, line_number: int) -> int:
    """Validate that value is a positive integer."""
    try:
        num = int(value)
        if num <= 0:
            raise InvalidDataError(
                f"{field} must be positive, got {num}",
                line_number=line_number,
                field=field
            )
        return num
    except ValueError:
        raise InvalidDataError(
            f"Invalid {field} '{value}' (expected integer)",
            line_number=line_number,
            field=field
        )


def validate_positive_float(value: str, field: str, line_number: int) -> float:
    """Validate that value is a positive number."""
    try:
        num = float(value)
        if num <= 0:
            raise InvalidDataError(
                f"{field} must be positive, got {num}",
                line_number=line_number,
                field=field
            )
        return num
    except ValueError:
        raise InvalidDataError(
            f"Invalid {field} '{value}' (expected number)",
            line_number=line_number,
            field=field
        )


def validate_sales_record(record: Dict, line_number: int) -> Dict:
    """
    Validate a single sales record.
    
    Args:
        record: Dictionary with sales data
        line_number: Line number for error reporting
        
    Returns:
        Validated record with converted types
        
    Raises:
        InvalidDataError or MissingFieldError
    """
    validated = {}
    
    # Check required fields
    for field in REQUIRED_FIELDS:
        if field not in record or not record[field].strip():
            raise MissingFieldError(field, line_number)
    
    # Validate and convert each field
    validated['date'] = validate_date(record['date'].strip(), line_number)
    validated['store_id'] = record['store_id'].strip()
    validated['product'] = record['product'].strip()
    validated['quantity'] = validate_positive_int(
        record['quantity'].strip(), 'quantity', line_number
    )
    validated['price'] = validate_positive_float(
        record['price'].strip(), 'price', line_number
    )
    
    # Optional region field
    validated['region'] = record.get('region', 'Unknown').strip()
    
    return validated


def validate_all_records(records: List[Dict]) -> Tuple[List[Dict], List[Dict]]:
    """
    Validate all records, collecting errors instead of stopping.
    
    Args:
        records: List of record dictionaries
        
    Returns:
        Tuple of (valid_records, error_list)
    """
    valid_records = []
    errors = []
    
    for i, record in enumerate(records, start=2):  # Start at 2 (after header)
        try:
            validated = validate_sales_record(record, i)
            valid_records.append(validated)
        except (InvalidDataError, MissingFieldError) as e:
            errors.append({
                'line': i,
                'error': str(e),
                'record': record
            })
    
    return valid_records, errors
```

---

## Solution: transformer.py

```python
"""Data transformation utilities."""

from typing import List, Dict
from collections import defaultdict


def calculate_totals(records: List[Dict]) -> List[Dict]:
    """
    Calculate line totals (quantity * price) for each record.
    
    Args:
        records: List of validated records
        
    Returns:
        Records with added 'total' field
    """
    for record in records:
        record['total'] = record['quantity'] * record['price']
    return records


def aggregate_by_store(records: List[Dict]) -> Dict[str, float]:
    """
    Aggregate sales by store_id.
    
    Args:
        records: List of records with 'total' field
        
    Returns:
        Dict mapping store_id to total sales
    """
    store_totals = defaultdict(float)
    
    for record in records:
        store_totals[record['store_id']] += record['total']
    
    return dict(sorted(store_totals.items(), key=lambda x: x[1], reverse=True))


def aggregate_by_product(records: List[Dict]) -> Dict[str, int]:
    """
    Aggregate sales by product.
    
    Args:
        records: List of records
        
    Returns:
        Dict mapping product to total quantity sold
    """
    product_quantities = defaultdict(int)
    
    for record in records:
        product_quantities[record['product']] += record['quantity']
    
    return dict(sorted(product_quantities.items(), key=lambda x: x[1], reverse=True))


def aggregate_by_region(records: List[Dict]) -> Dict[str, Dict]:
    """
    Aggregate sales by region.
    
    Args:
        records: List of records
        
    Returns:
        Dict with region statistics
    """
    region_data = defaultdict(lambda: {'total': 0.0, 'count': 0})
    
    for record in records:
        region = record['region']
        region_data[region]['total'] += record['total']
        region_data[region]['count'] += 1
    
    return dict(region_data)
```

---

## Solution: report_writer.py

```python
"""Report generation utilities."""

from datetime import datetime
from typing import List, Dict
from pathlib import Path
import csv


def write_summary_report(
    filepath: str, 
    valid_records: List[Dict], 
    errors: List[Dict],
    aggregations: Dict
) -> None:
    """
    Write a formatted summary report.
    
    Args:
        filepath: Output file path
        valid_records: List of valid records
        errors: List of error dictionaries
        aggregations: Dictionary with aggregated data
    """
    with open(filepath, 'w', encoding='utf-8') as f:
        # Header
        f.write("=" * 50 + "\n")
        f.write("       SALES PROCESSING REPORT\n")
        f.write("=" * 50 + "\n\n")
        
        # Timestamp
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        # Processing Statistics
        f.write("PROCESSING STATISTICS\n")
        f.write("-" * 30 + "\n")
        total = len(valid_records) + len(errors)
        f.write(f"Total records processed: {total}\n")
        f.write(f"Valid records: {len(valid_records)}\n")
        f.write(f"Error records: {len(errors)}\n\n")
        
        # Errors
        if errors:
            f.write("ERRORS\n")
            f.write("-" * 30 + "\n")
            for error in errors:
                f.write(f"Line {error['line']}: {error['error']}\n")
            f.write("\n")
        
        # Sales by Store
        f.write("SALES BY STORE\n")
        f.write("-" * 30 + "\n")
        for store, total in aggregations.get('by_store', {}).items():
            f.write(f"{store}: ${total:,.2f}\n")
        f.write("\n")
        
        # Sales by Product
        f.write("TOP PRODUCTS BY QUANTITY\n")
        f.write("-" * 30 + "\n")
        for i, (product, qty) in enumerate(
            list(aggregations.get('by_product', {}).items())[:5], 1
        ):
            f.write(f"{i}. {product}: {qty} units\n")
        f.write("\n")
        
        # Sales by Region
        f.write("SALES BY REGION\n")
        f.write("-" * 30 + "\n")
        for region, data in aggregations.get('by_region', {}).items():
            f.write(f"{region}: ${data['total']:,.2f} ({data['count']} orders)\n")
    
    print(f"Summary report saved to {filepath}")


def write_clean_csv(filepath: str, records: List[Dict]) -> None:
    """
    Write validated records to a clean CSV file.
    
    Args:
        filepath: Output file path
        records: List of validated records
    """
    if not records:
        print("No records to write")
        return
    
    fieldnames = list(records[0].keys())
    
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)
    
    print(f"Clean CSV saved to {filepath} ({len(records)} records)")


def write_error_log(filepath: str, errors: List[Dict]) -> None:
    """
    Write processing errors to a log file.
    
    Args:
        filepath: Output file path
        errors: List of error dictionaries
    """
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(f"Error Log - {datetime.now().isoformat()}\n")
        f.write("=" * 50 + "\n\n")
        
        for error in errors:
            f.write(f"Line {error['line']}:\n")
            f.write(f"  Error: {error['error']}\n")
            f.write(f"  Data: {error['record']}\n\n")
    
    print(f"Error log saved to {filepath} ({len(errors)} errors)")
```

---

## Solution: processor.py

```python
"""Main processing pipeline."""

from pathlib import Path
from typing import Dict, NamedTuple

from file_reader import read_csv_file
from validator import validate_all_records
from transformer import calculate_totals, aggregate_by_store, aggregate_by_product, aggregate_by_region
from report_writer import write_summary_report, write_clean_csv, write_error_log
from exceptions import FileProcessingError


class ProcessingResult(NamedTuple):
    """Result of processing a file."""
    total_records: int
    valid_records: int
    error_records: int
    success: bool


def process_sales_file(input_path: str, output_dir: str) -> ProcessingResult:
    """
    Main processing pipeline.
    
    1. Read the input file
    2. Validate all records
    3. Transform valid records
    4. Generate reports
    5. Handle any errors gracefully
    
    Args:
        input_path: Path to input CSV file
        output_dir: Directory for output files
        
    Returns:
        ProcessingResult with statistics
    """
    # Ensure output directory exists
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    try:
        # Step 1: Read file
        print(f"\nReading {input_path}...")
        records = read_csv_file(input_path)
        
        if not records:
            print("File is empty or contains no data rows")
            return ProcessingResult(0, 0, 0, True)
        
        # Step 2: Validate
        print("Validating records...")
        valid_records, errors = validate_all_records(records)
        
        # Step 3: Transform
        print("Transforming data...")
        valid_records = calculate_totals(valid_records)
        
        # Step 4: Aggregate
        aggregations = {
            'by_store': aggregate_by_store(valid_records),
            'by_product': aggregate_by_product(valid_records),
            'by_region': aggregate_by_region(valid_records)
        }
        
        # Step 5: Generate reports
        print("Generating reports...")
        
        summary_path = output_path / "summary_report.txt"
        write_summary_report(str(summary_path), valid_records, errors, aggregations)
        
        clean_csv_path = output_path / "clean_sales.csv"
        write_clean_csv(str(clean_csv_path), valid_records)
        
        if errors:
            error_log_path = output_path / "error_log.txt"
            write_error_log(str(error_log_path), errors)
        
        print("\nProcessing complete!")
        
        return ProcessingResult(
            total_records=len(records),
            valid_records=len(valid_records),
            error_records=len(errors),
            success=True
        )
        
    except FileProcessingError as e:
        print(f"Processing failed: {e}")
        return ProcessingResult(0, 0, 0, False)
    except Exception as e:
        print(f"Unexpected error: {e}")
        return ProcessingResult(0, 0, 0, False)


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python processor.py <input_file> [output_dir]")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "output"
    
    result = process_sales_file(input_file, output_dir)
    
    print(f"\nResults:")
    print(f"  Total: {result.total_records}")
    print(f"  Valid: {result.valid_records}")
    print(f"  Errors: {result.error_records}")
```

---

## Expected Output

```
$ python processor.py sample_sales.csv output

Reading sample_sales.csv...
Successfully read 7 records from sample_sales.csv
Validating records...
Transforming data...
Generating reports...
Summary report saved to output/summary_report.txt
Clean CSV saved to output/clean_sales.csv (3 records)
Error log saved to output/error_log.txt (4 errors)

Processing complete!

Results:
  Total: 7
  Valid: 3
  Errors: 4
```
