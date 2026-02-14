# Demo: File Operations and Context Managers

## Overview

This demo covers file reading, writing, and context manager usage. This is a **Code-focused** demo with emphasis on practical file operations.

**Estimated Time:** 25 minutes

---

## Phase 1: The Concept (Brief Discussion)

**Time:** 5 minutes

### Key Concepts to Cover

1. **File Modes:** r, w, a, x, and binary variants (rb, wb).
2. **Context Managers:** Why `with` is preferred over manual open/close.
3. **Encoding:** Why UTF-8 should be explicitly specified.

### Quick Whiteboard Sketch

Draw the file lifecycle:

```
open() --> read/write operations --> close()
   ^                                    |
   |____________ with statement ________|
                (automatic)
```

---

## Phase 2: The Code (Live Implementation)

**Time:** 20 minutes

### Step 1: Create Sample Data File

First, create a sample data file for reading:

```python
# code/file_demo.py
"""Demonstration of file operations."""

# Create sample data file
sample_data = """Alice,25,New York
Bob,30,Los Angeles
Charlie,35,Chicago
Diana,28,Houston
Eve,32,Phoenix"""

with open("data/sample.csv", "w", encoding="utf-8") as f:
    f.write(sample_data)

print("Created sample.csv")
```

**Note:** Create the data directory first:

```bash
mkdir -p code/data
```

### Step 2: Reading Files - Different Methods

Add to the file:

```python
print("\n--- Reading Entire File ---")
with open("data/sample.csv", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)
    print(f"File length: {len(content)} characters")


print("\n--- Reading Line by Line ---")
with open("data/sample.csv", "r", encoding="utf-8") as f:
    for line_num, line in enumerate(f, 1):
        print(f"Line {line_num}: {line.strip()}")


print("\n--- Reading into List ---")
with open("data/sample.csv", "r", encoding="utf-8") as f:
    lines = f.readlines()
    print(f"Total lines: {len(lines)}")
    print(f"First line: {lines[0].strip()}")
```

### Step 3: Parsing CSV Data

Add to the file:

```python
print("\n--- Parsing CSV Data ---")

def parse_csv(filename):
    """Parse a CSV file into a list of dictionaries."""
    records = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) == 3:
                records.append({
                    "name": parts[0],
                    "age": int(parts[1]),
                    "city": parts[2]
                })
    return records


people = parse_csv("data/sample.csv")
for person in people:
    print(f"{person['name']} is {person['age']} years old from {person['city']}")
```

### Step 4: Writing Files

Add to the file:

```python
print("\n--- Writing to File ---")

def save_report(data, filename):
    """Save data as a formatted report."""
    with open(filename, "w", encoding="utf-8") as f:
        f.write("=== Personnel Report ===\n\n")
        for person in data:
            f.write(f"Name: {person['name']}\n")
            f.write(f"Age: {person['age']}\n")
            f.write(f"City: {person['city']}\n")
            f.write("-" * 20 + "\n")
        f.write(f"\nTotal records: {len(data)}\n")
    print(f"Report saved to {filename}")


save_report(people, "data/report.txt")

# Verify by reading it back
with open("data/report.txt", "r", encoding="utf-8") as f:
    print(f.read())
```

### Step 5: Appending to Files

Add to the file:

```python
print("\n--- Appending to File ---")

def append_log(message, filename="data/app.log"):
    """Append a timestamped message to log file."""
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")


append_log("Application started")
append_log("Processing data...")
append_log("Application finished")

print("Log contents:")
with open("data/app.log", "r", encoding="utf-8") as f:
    print(f.read())
```

### Step 6: Working with Binary Files

Add to the file:

```python
print("\n--- Binary File Operations ---")

# Write binary data
binary_data = bytes([0x48, 0x65, 0x6c, 0x6c, 0x6f])  # "Hello" in bytes
with open("data/binary.bin", "wb") as f:
    f.write(binary_data)

# Read binary data
with open("data/binary.bin", "rb") as f:
    data = f.read()
    print(f"Binary data: {data}")
    print(f"As string: {data.decode('utf-8')}")
```

### Step 7: File Operations with pathlib

Add to the file:

```python
print("\n--- Using pathlib ---")

from pathlib import Path

data_dir = Path("data")

# List all files
print("Files in data/:")
for file_path in data_dir.iterdir():
    if file_path.is_file():
        size = file_path.stat().st_size
        print(f"  {file_path.name}: {size} bytes")

# Read and write with pathlib
content = Path("data/sample.csv").read_text(encoding="utf-8")
print(f"\nFirst 50 chars: {content[:50]}...")

# Create new file
Path("data/quick.txt").write_text("Quick file creation!", encoding="utf-8")
print("\nCreated quick.txt with pathlib")
```

### Step 8: Error Handling with Files

Add to the file:

```python
print("\n--- File Error Handling ---")

def safe_read(filename):
    """Read file with comprehensive error handling."""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"File not found: {filename}")
    except PermissionError:
        print(f"Permission denied: {filename}")
    except UnicodeDecodeError:
        print(f"Encoding error in: {filename}")
    except IOError as e:
        print(f"IO error: {e}")
    return None


safe_read("data/sample.csv")  # Works
safe_read("nonexistent.txt")  # FileNotFoundError
```

### Step 9: Run Complete Demo

```bash
python code/file_demo.py
```

---

## Wrap-Up Discussion

- **Always use with:** Guarantees file closure even on errors.
- **Specify encoding:** UTF-8 prevents encoding issues.
- **Choose the right mode:** r, w, a, x for different purposes.
- **pathlib vs os:** pathlib is more Pythonic, use it for new code.

## Common Issues to Address

1. Forgetting to close files (solved by `with`).
2. Using wrong mode (w overwrites, a appends).
3. Encoding errors with non-ASCII characters.
