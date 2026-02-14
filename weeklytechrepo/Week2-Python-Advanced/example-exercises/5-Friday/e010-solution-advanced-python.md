# Example Solutions: Decorators and Generators

These are example solutions for the e010 Advanced Python exercise.

---

## Solution: decorators.py

```python
"""Custom decorators for the data processing library."""

from functools import wraps
import time
from typing import Callable, Any, Tuple


def timer(func: Callable) -> Callable:
    """
    Measure and print function execution time.
    
    Usage:
        @timer
        def slow_function():
            time.sleep(1)
    """
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper


def logger(func: Callable) -> Callable:
    """
    Log function calls with arguments and return value.
    
    Usage:
        @logger
        def add(a, b):
            return a + b
    """
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        args_repr = [repr(a) for a in args]
        kwargs_repr = [f"{k}={v!r}" for k, v in kwargs.items()]
        signature = ", ".join(args_repr + kwargs_repr)
        
        print(f"Calling {func.__name__}({signature})")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result!r}")
        
        return result
    return wrapper


def retry(
    max_attempts: int = 3, 
    delay: float = 1.0, 
    exceptions: Tuple = (Exception,)
) -> Callable:
    """
    Retry a function on failure.
    
    Args:
        max_attempts: Maximum number of retry attempts
        delay: Seconds to wait between retries
        exceptions: Tuple of exceptions to catch
    
    Usage:
        @retry(max_attempts=3, delay=0.5)
        def flaky_api_call():
            pass
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_exception = None
            
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e
                    if attempt < max_attempts:
                        print(f"Attempt {attempt} failed: {e}. Retrying in {delay}s...")
                        time.sleep(delay)
                    else:
                        print(f"Attempt {attempt} failed: {e}. No more retries.")
            
            raise last_exception
        return wrapper
    return decorator


def cache(max_size: int = 128) -> Callable:
    """
    Cache function results with inspection capabilities.
    
    Args:
        max_size: Maximum number of cached results
    
    Usage:
        @cache(max_size=100)
        def expensive_computation(x):
            return x ** 2
        
        expensive_computation.cache_info()
        expensive_computation.cache_clear()
    """
    def decorator(func: Callable) -> Callable:
        _cache = {}
        _hits = 0
        _misses = 0
        
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            nonlocal _hits, _misses
            
            # Create cache key
            key = (args, tuple(sorted(kwargs.items())))
            
            if key in _cache:
                _hits += 1
                return _cache[key]
            
            _misses += 1
            result = func(*args, **kwargs)
            
            # Evict oldest if at capacity
            if len(_cache) >= max_size:
                oldest = next(iter(_cache))
                del _cache[oldest]
            
            _cache[key] = result
            return result
        
        def cache_info():
            """Return cache statistics."""
            total = _hits + _misses
            hit_rate = (_hits / total * 100) if total > 0 else 0
            return {
                'hits': _hits,
                'misses': _misses,
                'size': len(_cache),
                'max_size': max_size,
                'hit_rate': f"{hit_rate:.1f}%"
            }
        
        def cache_clear():
            """Clear the cache."""
            nonlocal _hits, _misses
            _cache.clear()
            _hits = 0
            _misses = 0
        
        wrapper.cache_info = cache_info
        wrapper.cache_clear = cache_clear
        
        return wrapper
    return decorator


def validate_args(**validators):
    """
    Validate function arguments using provided validators.
    
    Usage:
        @validate_args(name=lambda x: len(x) > 0, age=lambda x: x >= 0)
        def create_user(name, age):
            pass
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            # Get function signature
            import inspect
            sig = inspect.signature(func)
            bound = sig.bind(*args, **kwargs)
            bound.apply_defaults()
            
            # Validate each argument
            for arg_name, validator in validators.items():
                if arg_name in bound.arguments:
                    value = bound.arguments[arg_name]
                    if not validator(value):
                        raise ValueError(f"Validation failed for '{arg_name}': {value}")
            
            return func(*args, **kwargs)
        return wrapper
    return decorator
```

---

## Solution: generators.py

```python
"""Generator functions for data processing."""

from typing import Iterator, Callable, Any, List, Dict
from pathlib import Path


def read_lines(filepath: str, encoding: str = 'utf-8') -> Iterator[str]:
    """
    Yield lines from a file one at a time.
    
    - Strip whitespace from each line
    - Skip empty lines
    - Handle encoding errors gracefully
    
    Args:
        filepath: Path to the file
        encoding: File encoding
        
    Yields:
        Non-empty, stripped lines
    """
    try:
        with open(filepath, 'r', encoding=encoding, errors='replace') as f:
            for line in f:
                stripped = line.strip()
                if stripped:
                    yield stripped
    except IOError as e:
        print(f"Error reading {filepath}: {e}")
        return


def batch(iterable: Iterator, size: int) -> Iterator[List]:
    """
    Yield items in batches of the specified size.
    
    Args:
        iterable: Input iterable
        size: Batch size
        
    Yields:
        Lists of items up to batch size
    """
    current_batch = []
    
    for item in iterable:
        current_batch.append(item)
        if len(current_batch) >= size:
            yield current_batch
            current_batch = []
    
    # Yield remaining items
    if current_batch:
        yield current_batch


def filter_by(iterable: Iterator, predicate: Callable[[Any], bool]) -> Iterator:
    """
    Yield items that match the predicate.
    
    Args:
        iterable: Input iterable
        predicate: Function that returns True for items to include
        
    Yields:
        Items matching the predicate
    """
    for item in iterable:
        if predicate(item):
            yield item


def filter_errors(log_lines: Iterator[str]) -> Iterator[str]:
    """
    Yield only lines containing 'ERROR'.
    
    Args:
        log_lines: Iterator of log lines
        
    Yields:
        Lines containing 'ERROR'
    """
    for line in log_lines:
        if 'ERROR' in line:
            yield line


def filter_by_field(
    records: Iterator[Dict], 
    field: str, 
    value: Any
) -> Iterator[Dict]:
    """
    Yield records where record[field] == value.
    
    Args:
        records: Iterator of dictionaries
        field: Field name to filter on
        value: Value to match
        
    Yields:
        Matching records
    """
    for record in records:
        if record.get(field) == value:
            yield record


def map_transform(iterable: Iterator, transform: Callable) -> Iterator:
    """
    Apply a transformation to each item.
    
    Args:
        iterable: Input iterable
        transform: Function to apply to each item
        
    Yields:
        Transformed items
    """
    for item in iterable:
        yield transform(item)


def take(iterable: Iterator, n: int) -> Iterator:
    """
    Take only the first n items.
    
    Args:
        iterable: Input iterable
        n: Number of items to take
        
    Yields:
        Up to n items
    """
    count = 0
    for item in iterable:
        if count >= n:
            return
        yield item
        count += 1


def skip(iterable: Iterator, n: int) -> Iterator:
    """
    Skip the first n items.
    
    Args:
        iterable: Input iterable
        n: Number of items to skip
        
    Yields:
        Items after the first n
    """
    count = 0
    for item in iterable:
        if count >= n:
            yield item
        count += 1


def unique(iterable: Iterator, key: Callable = None) -> Iterator:
    """
    Yield unique items based on a key function.
    
    Args:
        iterable: Input iterable
        key: Function to extract comparison key (default: identity)
        
    Yields:
        Unique items
    """
    seen = set()
    
    for item in iterable:
        k = key(item) if key else item
        if k not in seen:
            seen.add(k)
            yield item
```

---

## Solution: pipeline.py

```python
"""Generator-based processing pipeline."""

from typing import Callable, Iterator, Any, List
import json
from datetime import datetime


def create_pipeline(*stages: Callable) -> Callable:
    """
    Create a processing pipeline from multiple generator functions.
    
    Args:
        *stages: Generator functions to chain
        
    Returns:
        Function that takes initial input and returns final iterator
    """
    def pipeline(source) -> Iterator:
        result = source
        for stage in stages:
            result = stage(result)
        return result
    
    return pipeline


# Example pipeline stages

def parse_csv_line(lines: Iterator[str]) -> Iterator[dict]:
    """Convert CSV lines to dictionaries."""
    header = None
    
    for line in lines:
        parts = [p.strip() for p in line.split(',')]
        
        if header is None:
            header = parts
        else:
            if len(parts) == len(header):
                yield dict(zip(header, parts))


def parse_json_lines(lines: Iterator[str]) -> Iterator[dict]:
    """Parse JSON lines format."""
    for line in lines:
        try:
            yield json.loads(line)
        except json.JSONDecodeError:
            continue  # Skip invalid lines


def validate_records(records: Iterator[dict]) -> Iterator[dict]:
    """Yield only valid records, skip invalid ones."""
    required_fields = ['timestamp', 'level', 'message']
    
    for record in records:
        if all(field in record for field in required_fields):
            yield record


def enrich_records(records: Iterator[dict]) -> Iterator[dict]:
    """Add calculated fields to each record."""
    for record in records:
        # Add processing timestamp
        record['processed_at'] = datetime.now().isoformat()
        
        # Add message length
        if 'message' in record:
            record['message_length'] = len(record['message'])
        
        yield record


def deduplicate(records: Iterator[dict], key_field: str) -> Iterator[dict]:
    """Yield unique records based on a key field."""
    seen = set()
    
    for record in records:
        key = record.get(key_field)
        if key and key not in seen:
            seen.add(key)
            yield record
```

---

## Solution: log_analyzer.py

```python
"""Log analysis using decorators and generators."""

from collections import Counter
from datetime import datetime
from typing import Dict, List, Iterator

from decorators import timer, logger, cache, retry
from generators import read_lines, batch, filter_errors, filter_by
from pipeline import create_pipeline


@cache(max_size=1000)
def parse_log_line(line: str) -> Dict:
    """
    Parse a single log line into structured data.
    
    Expected format: "YYYY-MM-DD HH:MM:SS LEVEL Message"
    
    Args:
        line: Raw log line
        
    Returns:
        Parsed log entry as dictionary
    """
    parts = line.split(' ', 3)
    
    if len(parts) < 4:
        return None
    
    try:
        timestamp_str = f"{parts[0]} {parts[1]}"
        timestamp = datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S')
        
        return {
            'timestamp': timestamp,
            'level': parts[2],
            'message': parts[3] if len(parts) > 3 else ''
        }
    except (ValueError, IndexError):
        return None


@timer
@logger
def analyze_logs(log_path: str) -> Dict:
    """
    Analyze a log file and return statistics.
    
    Args:
        log_path: Path to log file
        
    Returns:
        Dictionary with analysis results
    """
    level_counts = Counter()
    total_lines = 0
    error_messages = []
    
    for line in read_lines(log_path):
        total_lines += 1
        parsed = parse_log_line(line)
        
        if parsed:
            level_counts[parsed['level']] += 1
            
            if parsed['level'] == 'ERROR':
                error_messages.append(parsed['message'])
    
    return {
        'total_lines': total_lines,
        'level_counts': dict(level_counts),
        'error_count': len(error_messages),
        'cache_stats': parse_log_line.cache_info()
    }


def count_by_level(log_path: str) -> Dict[str, int]:
    """
    Count log entries by level (INFO, WARNING, ERROR).
    
    Args:
        log_path: Path to log file
        
    Returns:
        Dictionary with counts per level
    """
    counts = Counter()
    
    for line in read_lines(log_path):
        parsed = parse_log_line(line)
        if parsed:
            counts[parsed['level']] += 1
    
    return dict(counts)


def get_error_summary(log_path: str, top_n: int = 10) -> List[tuple]:
    """
    Get top N most common error messages.
    
    Args:
        log_path: Path to log file
        top_n: Number of top errors to return
        
    Returns:
        List of (message, count) tuples
    """
    error_counter = Counter()
    
    for line in filter_errors(read_lines(log_path)):
        parsed = parse_log_line(line)
        if parsed:
            error_counter[parsed['message']] += 1
    
    return error_counter.most_common(top_n)


def process_logs_in_batches(log_path: str, batch_size: int = 1000) -> Iterator[List[Dict]]:
    """
    Process logs in batches for database insertion.
    
    Args:
        log_path: Path to log file
        batch_size: Number of records per batch
        
    Yields:
        Batches of parsed log entries
    """
    def parse_lines(lines):
        for line in lines:
            parsed = parse_log_line(line)
            if parsed:
                yield parsed
    
    lines = read_lines(log_path)
    parsed = parse_lines(lines)
    
    for log_batch in batch(parsed, batch_size):
        yield log_batch


# Main script
if __name__ == "__main__":
    import sys
    
    log_file = sys.argv[1] if len(sys.argv) > 1 else 'samples/app.log'
    
    print("=" * 50)
    print("LOG ANALYSIS")
    print("=" * 50)
    
    # Run analysis
    results = analyze_logs(log_file)
    
    print("\nLevel Counts:")
    for level, count in results['level_counts'].items():
        print(f"  {level}: {count}")
    
    print("\nTop Errors:")
    for message, count in get_error_summary(log_file, 5):
        print(f"  [{count}] {message[:50]}...")
    
    print("\nCache Statistics:")
    cache_info = results['cache_stats']
    print(f"  Hits: {cache_info['hits']}")
    print(f"  Misses: {cache_info['misses']}")
    print(f"  Hit Rate: {cache_info['hit_rate']}")
```

---

## Solution: test_decorators.py

```python
"""Tests for custom decorators."""

import pytest
import time

from decorators import timer, logger, retry, cache


def test_timer_returns_result():
    """Timer decorator should not affect return value."""
    @timer
    def add(a, b):
        return a + b
    
    result = add(2, 3)
    assert result == 5


def test_timer_preserves_function_name():
    """Timer should preserve __name__."""
    @timer
    def my_function():
        pass
    
    assert my_function.__name__ == 'my_function'


def test_retry_succeeds_eventually():
    """Retry should succeed if function works within attempts."""
    attempt_count = 0
    
    @retry(max_attempts=3, delay=0.1)
    def flaky_function():
        nonlocal attempt_count
        attempt_count += 1
        if attempt_count < 3:
            raise ValueError("Not yet")
        return "success"
    
    result = flaky_function()
    assert result == "success"
    assert attempt_count == 3


def test_retry_raises_after_max_attempts():
    """Retry should raise after max attempts exhausted."""
    @retry(max_attempts=2, delay=0.01)
    def always_fails():
        raise ValueError("Always fails")
    
    with pytest.raises(ValueError):
        always_fails()


def test_cache_returns_cached_value():
    """Cache should return same value without recomputing."""
    call_count = 0
    
    @cache(max_size=10)
    def expensive(x):
        nonlocal call_count
        call_count += 1
        return x ** 2
    
    result1 = expensive(5)
    result2 = expensive(5)
    
    assert result1 == 25
    assert result2 == 25
    assert call_count == 1  # Only called once


def test_cache_info_tracks_hits():
    """Cache info should track hits and misses."""
    @cache(max_size=10)
    def compute(x):
        return x * 2
    
    compute(1)  # Miss
    compute(2)  # Miss
    compute(1)  # Hit
    compute(1)  # Hit
    
    info = compute.cache_info()
    assert info['hits'] == 2
    assert info['misses'] == 2


def test_cache_clear():
    """Cache clear should reset cache and stats."""
    @cache(max_size=10)
    def compute(x):
        return x
    
    compute(1)
    compute(1)
    
    compute.cache_clear()
    info = compute.cache_info()
    
    assert info['hits'] == 0
    assert info['misses'] == 0
    assert info['size'] == 0
```

---

## Solution: test_generators.py

```python
"""Tests for generator functions."""

import pytest
from generators import read_lines, batch, filter_by, unique, take, skip


def test_batch_correct_sizes():
    """Batch should yield correct batch sizes."""
    result = list(batch(range(7), 3))
    
    assert len(result) == 3
    assert result[0] == [0, 1, 2]
    assert result[1] == [3, 4, 5]
    assert result[2] == [6]


def test_batch_empty_input():
    """Batch should handle empty input."""
    result = list(batch([], 3))
    assert result == []


def test_filter_by_predicate():
    """Filter should only yield matching items."""
    evens = list(filter_by(range(10), lambda x: x % 2 == 0))
    assert evens == [0, 2, 4, 6, 8]


def test_filter_by_empty():
    """Filter should handle no matches."""
    result = list(filter_by([1, 3, 5], lambda x: x % 2 == 0))
    assert result == []


def test_unique_removes_duplicates():
    """Unique should remove duplicate items."""
    items = [1, 2, 2, 3, 1, 4, 3]
    result = list(unique(items))
    assert result == [1, 2, 3, 4]


def test_unique_with_key():
    """Unique should support key function."""
    items = [{'id': 1, 'name': 'a'}, {'id': 1, 'name': 'b'}, {'id': 2, 'name': 'c'}]
    result = list(unique(items, key=lambda x: x['id']))
    assert len(result) == 2


def test_take_limits_items():
    """Take should limit to n items."""
    result = list(take(range(100), 5))
    assert result == [0, 1, 2, 3, 4]


def test_skip_skips_items():
    """Skip should skip first n items."""
    result = list(skip(range(10), 5))
    assert result == [5, 6, 7, 8, 9]
```

---

## Expected Output

```
$ python log_analyzer.py samples/app.log

==================================================
LOG ANALYSIS
==================================================

Calling analyze_logs('samples/app.log')
analyze_logs took 0.0234 seconds
analyze_logs returned {'total_lines': 12, ...}

Level Counts:
  INFO: 8
  WARNING: 2
  ERROR: 2

Top Errors:
  [1] Database connection failed: timeout...
  [1] Database connection failed: refused...

Cache Statistics:
  Hits: 0
  Misses: 12
  Hit Rate: 0.0%
```
