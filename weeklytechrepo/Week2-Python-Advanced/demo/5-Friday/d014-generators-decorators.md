# Demo: Generators and Decorators

## Overview

This demo covers generators for large data processing, custom decorators, and functools patterns. This is a **Hybrid** demo explaining concepts before implementation.

**Estimated Time:** 35 minutes

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 10 minutes

### Open the Diagrams

1. Open `diagrams/generator-flow.mermaid` for generator execution model.
2. Open `diagrams/decorator-pattern.mermaid` for decorator wrapping.

### Discussion Points

**Generators:**

1. **yield vs return:** yield pauses and can resume; return ends.
2. **Memory efficiency:** Generate values on demand, not all at once.
3. **Lazy evaluation:** Computation happens only when needed.

**Decorators:**

1. **Function wrapping:** Decorators wrap functions to add behavior.
2. **The @ syntax:** Syntactic sugar for `func = decorator(func)`.
3. **Common uses:** Logging, timing, caching, authentication.

### Key Questions for the Class

- "When would you use a generator instead of a list?"
- "How can decorators help reduce code duplication?"
- "What happens to the original function's name when decorated?"

---

## Phase 2: The Code (Live Implementation)

**Time:** 25 minutes

### Step 1: Basic Generator

Create `code/generator_demo.py`:

```python
"""Demonstration of generators."""

import sys

# =========================================
# BASIC GENERATORS
# =========================================
print("=" * 50)
print("GENERATOR BASICS")
print("=" * 50)


def count_up_to(n):
    """Generate numbers from 1 to n."""
    print("Generator started")
    i = 1
    while i <= n:
        print(f"About to yield {i}")
        yield i
        print(f"Resumed after yielding {i}")
        i += 1
    print("Generator finished")


print("\n--- Step-by-step execution ---")
gen = count_up_to(3)
print(f"Generator object: {gen}")
print(f"\nCalling next():")
print(f"Got: {next(gen)}")
print(f"Got: {next(gen)}")
print(f"Got: {next(gen)}")
# next(gen) would raise StopIteration
```

### Step 2: Memory Comparison

Add to the file:

```python
# =========================================
# MEMORY EFFICIENCY
# =========================================
print("\n" + "=" * 50)
print("MEMORY EFFICIENCY")
print("=" * 50)


def generate_squares(n):
    """Generate squares lazily."""
    for i in range(n):
        yield i ** 2


# Compare memory usage
list_squares = [x**2 for x in range(10000)]
gen_squares = (x**2 for x in range(10000))

print(f"\nList of 10,000 squares: {sys.getsizeof(list_squares):,} bytes")
print(f"Generator for 10,000: {sys.getsizeof(gen_squares):,} bytes")
print(f"Memory savings: {sys.getsizeof(list_squares) / sys.getsizeof(gen_squares):.0f}x")
```

### Step 3: Practical Generator - File Processing

Add to the file:

```python
# =========================================
# PRACTICAL: FILE PROCESSING
# =========================================
print("\n" + "=" * 50)
print("FILE PROCESSING GENERATOR")
print("=" * 50)


def read_large_file(filepath):
    """Read file line by line without loading all into memory."""
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            yield line.strip()


def filter_errors(lines):
    """Filter generator to only error lines."""
    for line in lines:
        if "ERROR" in line:
            yield line


def parse_errors(error_lines):
    """Parse error lines into structured data."""
    for line in error_lines:
        parts = line.split(" - ")
        if len(parts) >= 2:
            yield {"timestamp": parts[0], "message": parts[1]}


# Create sample log file
sample_log = """2024-01-01 10:00:00 - INFO - Application started
2024-01-01 10:01:00 - ERROR - Database connection failed
2024-01-01 10:02:00 - INFO - Retrying connection
2024-01-01 10:03:00 - ERROR - Connection timeout
2024-01-01 10:04:00 - INFO - Connection established"""

with open("data/sample.log", "w") as f:
    f.write(sample_log)

# Build a processing pipeline (generators chain together)
print("\nError processing pipeline:")
lines = read_large_file("data/sample.log")
errors = filter_errors(lines)
parsed = parse_errors(errors)

for error in parsed:
    print(f"  {error}")
```

### Step 4: Generator Expressions

Add to the file:

```python
# =========================================
# GENERATOR EXPRESSIONS
# =========================================
print("\n" + "=" * 50)
print("GENERATOR EXPRESSIONS")
print("=" * 50)

# List comprehension vs generator expression
numbers = [1, 2, 3, 4, 5]

list_result = [x**2 for x in numbers]  # Creates list
gen_result = (x**2 for x in numbers)   # Creates generator

print(f"\nList result: {list_result}")
print(f"Generator result: {gen_result}")

# Use with functions that consume iterables
total = sum(x**2 for x in range(1000))
print(f"Sum of squares (0-999): {total}")

has_even = any(x % 2 == 0 for x in [1, 3, 4, 7])
print(f"Has even number: {has_even}")
```

### Now create the decorator demo:

Create `code/decorator_demo.py`:

```python
"""Demonstration of decorators."""

from functools import wraps
import time

# =========================================
# BASIC DECORATOR
# =========================================
print("=" * 50)
print("BASIC DECORATOR")
print("=" * 50)


def simple_decorator(func):
    """A simple decorator that prints before and after."""
    def wrapper(*args, **kwargs):
        print(f"Before calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"After calling {func.__name__}")
        return result
    return wrapper


@simple_decorator
def greet(name):
    """Greet someone."""
    print(f"Hello, {name}!")
    return f"Greeted {name}"


print("\n--- Calling decorated function ---")
result = greet("Alice")
print(f"Return value: {result}")
```

### Step 5: Preserving Metadata with @wraps

Add to `code/decorator_demo.py`:

```python
# =========================================
# PRESERVING METADATA
# =========================================
print("\n" + "=" * 50)
print("PRESERVING METADATA WITH @wraps")
print("=" * 50)


def better_decorator(func):
    """Decorator that preserves function metadata."""
    @wraps(func)  # This preserves __name__, __doc__, etc.
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


@better_decorator
def documented_function():
    """This function has documentation."""
    pass


# Without @wraps, metadata is lost
print(f"\nFunction name: {documented_function.__name__}")
print(f"Docstring: {documented_function.__doc__}")
```

### Step 6: Practical Decorators

Add to the file:

```python
# =========================================
# PRACTICAL DECORATORS
# =========================================
print("\n" + "=" * 50)
print("PRACTICAL DECORATORS")
print("=" * 50)


# Timer decorator
def timer(func):
    """Measure function execution time."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper


# Logger decorator
def logger(func):
    """Log function calls with arguments."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        args_repr = [repr(a) for a in args]
        kwargs_repr = [f"{k}={v!r}" for k, v in kwargs.items()]
        signature = ", ".join(args_repr + kwargs_repr)
        print(f"Calling {func.__name__}({signature})")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result!r}")
        return result
    return wrapper


@timer
@logger
def slow_add(a, b):
    """Add two numbers slowly."""
    time.sleep(0.1)
    return a + b


print("\n--- Timer and Logger ---")
result = slow_add(5, 3)
```

### Step 7: Decorator with Arguments

Add to the file:

```python
# =========================================
# DECORATOR WITH ARGUMENTS
# =========================================
print("\n" + "=" * 50)
print("DECORATOR WITH ARGUMENTS")
print("=" * 50)


def repeat(times):
    """Decorator that repeats function execution."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator


@repeat(times=3)
def say_hello(name):
    """Say hello to someone."""
    print(f"Hello, {name}!")


print("\n--- Repeat decorator ---")
say_hello("World")
```

### Step 8: Caching with functools.lru_cache

Add to the file:

```python
# =========================================
# CACHING WITH lru_cache
# =========================================
print("\n" + "=" * 50)
print("CACHING WITH lru_cache")
print("=" * 50)

from functools import lru_cache


@lru_cache(maxsize=128)
def fibonacci(n):
    """Calculate Fibonacci number with caching."""
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


print("\n--- Fibonacci with caching ---")
start = time.perf_counter()
result = fibonacci(35)
end = time.perf_counter()
print(f"fibonacci(35) = {result}")
print(f"Time: {end - start:.4f} seconds")
print(f"Cache info: {fibonacci.cache_info()}")
```

### Step 9: Run Both Demos

```bash
python code/generator_demo.py
python code/decorator_demo.py
```

---

## Wrap-Up Discussion

- **Generators:** Memory-efficient iteration with lazy evaluation.
- **Decorators:** Add behavior to functions without modifying them.
- **functools:** Built-in decorators like lru_cache for caching.
- **Best Practices:** Use @wraps, keep decorators focused.

## Common Issues to Address

1. Forgetting @wraps and losing function metadata.
2. Decorator order matters (bottom-up application).
3. Generator exhaustion (can only iterate once).
