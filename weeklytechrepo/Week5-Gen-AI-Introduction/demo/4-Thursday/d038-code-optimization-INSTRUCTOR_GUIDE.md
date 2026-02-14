# Instructor Demo: AI Code Optimization and Review

## Demo ID: d038

## Overview

This demo shows how to use AI tools to optimize and refactor real code examples. The instructor demonstrates before-and-after analysis of code improvements, AI-assisted debugging, and using AI for code review -- all focused on data engineering tasks.

## Demo Philosophy: Draw First, Code Second

Draw the optimization workflow:

```
+-----------------+       +-----------------+       +-----------------+
|  Original Code  |  -->  |  AI Analysis    |  -->  |  Optimized Code |
|  (Working but   |       |  - Performance  |       |  (Reviewed and  |
|   suboptimal)   |       |  - Readability  |       |   validated)    |
|                 |       |  - Security     |       |                 |
+-----------------+       +-----------------+       +-----------------+
                                  |
                                  v
                          +-----------------+
                          |  Human Review   |
                          |  - Verify fix   |
                          |  - Check logic  |
                          |  - Test results |
                          +-----------------+
```

## Prerequisites

- VS Code with Copilot
- Access to ChatGPT/Claude for longer prompts
- Python installed for running before/after code
- Screen shared with trainees

## Time Estimate

25-30 minutes

---

## Demo Script

### Section 1: SQL Optimization (10 minutes)

**Instructor says:** "Let's take a real-world slow query and see how AI suggests optimizations."

#### The "Before" Query

```sql
-- This query takes 45 seconds and scans 2 TB
SELECT 
    c.customer_name,
    c.email,
    c.city,
    o.order_id,
    o.order_date,
    o.total_amount,
    p.product_name,
    p.category,
    p.unit_price
FROM `project.analytics.orders` o
CROSS JOIN `project.analytics.customers` c
JOIN `project.analytics.products` p ON o.product_id = p.product_id
WHERE o.customer_id = c.customer_id
AND o.order_date >= '2024-01-01'
AND o.order_date <= '2024-12-31'
AND p.category = 'Electronics'
ORDER BY o.total_amount DESC
```

**Submit to AI:**

```
Optimize this BigQuery query for performance and cost.
The orders table has 500 million rows, partitioned by 
order_date and clustered by customer_id. The customers 
table has 10M rows. The products table has 50K rows.

Current performance: 45 seconds, 2 TB scanned.

Identify all issues and provide an optimized version 
with explanations.

[paste query above]
```

**Walk through the AI's suggestions on the whiteboard:**

1. **CROSS JOIN -> INNER JOIN**: The WHERE clause with `o.customer_id = c.customer_id` makes this effectively an INNER JOIN but without the optimizer's benefit
2. **SELECT * fields -> specific columns**: Reduce data scanned
3. **Partition pruning**: Ensure date filter uses partition column efficiently
4. **Filter pushdown**: Move category filter to a CTE or use it to reduce the join set
5. **Column elimination**: Only select columns actually needed

**Show the "After" query side by side.**

### Section 2: Python Refactoring (8 minutes)

**Instructor says:** "Now let's refactor Python code."

#### The "Before" Code

```python
def get_customer_summary(file_path):
    import csv
    results = []
    with open(file_path, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)
        for row in reader:
            customer_id = row[0]
            amount = float(row[3])
            date = row[2]
            found = False
            for r in results:
                if r['customer_id'] == customer_id:
                    r['total'] += amount
                    r['count'] += 1
                    if date > r['last_date']:
                        r['last_date'] = date
                    found = True
                    break
            if not found:
                results.append({
                    'customer_id': customer_id,
                    'total': amount,
                    'count': 1,
                    'last_date': date
                })
    return results
```

**Submit to AI (via Copilot Chat):**

```
Refactor this function for:
1. Performance (it currently takes 30 minutes for 10M rows)
2. Readability
3. Error handling
4. Modern Python best practices

Explain each change.
```

**Show the refactored version** (likely uses pandas with groupby). Discuss:

- The performance improvement from vectorized operations
- Added error handling
- Type hints and docstring
- Why the original O(n*m) loop was problematic

### Section 3: AI-Assisted Debugging (7 minutes)

**Instructor says:** "Let's use AI to debug a real error."

**Show this error scenario:**

```python
# This code produces incorrect results -- the total 
# doesn't match the sum of individual line items

import pandas as pd

def calculate_order_total(orders_df):
    """Calculate total per order including tax."""
    orders_df['line_total'] = orders_df['quantity'] * orders_df['unit_price']
    orders_df['tax'] = orders_df['line_total'] * 0.08
    orders_df['line_with_tax'] = orders_df['line_total'] + orders_df['tax']
    
    totals = orders_df.groupby('order_id').agg(
        subtotal=('line_total', 'sum'),
        total_tax=('tax', 'sum'),
        grand_total=('line_with_tax', 'sum')
    ).reset_index()
    
    return orders_df, totals
```

**The bug:** The function modifies the input DataFrame in place (no `.copy()`), which means calling it multiple times accumulates incorrect values.

**Submit to AI:**

```
This function produces incorrect results when called 
multiple times on the same DataFrame. The totals keep 
increasing. Find the bug and fix it.

[paste code]
```

**Show how AI identifies the mutation issue** and suggests using `.copy()` or `.assign()`.

### Section 4: Code Review Pattern (5 minutes)

**Instructor says:** "Finally, let's use AI as a first-pass code reviewer."

**Submit a code block for review:**

```
Review this Python function as if you are a senior 
engineer doing a code review. Format your feedback 
as you would in a pull request review: line-by-line 
comments with severity (CRITICAL/MAJOR/MINOR/NIT).

[paste a function with 3-4 intentional issues]
```

**Show the review output.** Discuss:

- Which findings are valid?
- Did AI catch the bugs you planted?
- What did it miss?
- Would you approve this PR based on the AI review alone?

---

## Key Discussion Points

1. **AI as first-pass reviewer**: Catches common issues, but human review is still essential
2. **Before/after analysis**: Always understand WHY the optimization works
3. **Measure improvements**: Run both versions and compare (don't just trust the AI)
4. **Debugging with AI**: Provide full context (error, code, expected behavior) for best results
5. **Team code review**: AI supplements but does not replace human reviewers

## Common Trainee Questions

- **Q: "Can AI replace code review?"**
  A: No. AI catches syntax and common pattern issues, but cannot evaluate architecture, business logic, or team conventions.

- **Q: "Should I optimize all code with AI?"**
  A: Only optimize when there is a performance problem. Premature optimization wastes time.

- **Q: "How reliable are AI optimization suggestions?"**
  A: Generally good for common patterns, but always benchmark before and after.

## Related Written Content

- [c237 - AI-Assisted Testing](../../content/4-Thursday/c237-ai-testing.md)
- [c238 - AI-Assisted Debugging](../../content/4-Thursday/c238-ai-debugging.md)
- [c239 - AI for Data Engineering](../../content/4-Thursday/c239-ai-data-engineering.md)

## Transition

After this demo, trainees are prepared for the AI Code Review exercise (e024), where they will review AI-generated code samples themselves.
