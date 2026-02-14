# Instructor Demo: Prompt Engineering Techniques

## Demo ID: d033

## Overview

This live demo walks trainees through prompt engineering techniques, showing zero-shot, few-shot, and chain-of-thought patterns side by side. The instructor demonstrates how each technique improves output quality for data engineering tasks.

## Demo Philosophy: Draw First, Code Second

Before opening any AI tool, draw the prompt structure on the whiteboard to establish the mental model:

```
+---------------------------------------------+
|  PROMPT STRUCTURE                           |
|                                             |
|  1. ROLE     "You are a ___"               |
|  2. TASK     "Do this specific thing"       |
|  3. CONTEXT  "Given these details..."       |
|  4. FORMAT   "Return as ___"               |
|  5. CONSTRAINTS "Do not ___"               |
+---------------------------------------------+
```

Draw the progression from zero-shot to few-shot:

```
Zero-Shot:           Few-Shot:              Chain-of-Thought:
+--------+          +--------+             +--------+
| Task   |          | Ex 1   |             | Task   |
|        |          | Ex 2   |             |        |
+--------+          | Task   |             | Step 1 |
                    +--------+             | Step 2 |
                                           | Step 3 |
                                           +--------+
```

## Prerequisites

- Screen shared with trainees
- Access to ChatGPT, Claude, or Gemini (visible on screen)
- Whiteboard or drawing tool available

## Time Estimate

25-30 minutes

---

## Demo Script

### Section 1: Zero-Shot (8 minutes)

**Instructor says:** "Let's start with the simplest technique -- zero-shot prompting. No examples, just a clear instruction."

#### Demo 1.1: Simple SQL Generation

**Type this prompt live:**

```
Write a BigQuery SQL query to find the top 10 
customers by total purchase amount from the 
orders table. The table has columns: order_id, 
customer_id, order_date, total_amount.
```

**Show the output. Then improve it:**

```
You are a BigQuery SQL expert.

Write a query to find the top 10 customers by total 
purchase amount.

Table: analytics.orders
Columns: order_id (INT64), customer_id (INT64), 
         order_date (DATE), total_amount (NUMERIC)

Requirements:
- Use standard SQL
- Include customer_id and total spent
- Add a comment header
- Order descending

Output only the SQL query.
```

**Discuss:** "Notice how adding role, schema details, and constraints transformed the output. The second version is more reliable and more useful."

### Section 2: Few-Shot (8 minutes)

**Instructor says:** "Now let's teach the model a pattern using examples."

#### Demo 1.2: Format Enforcement

**Type this prompt:**

```
Convert SQL query descriptions into standardized 
documentation entries.

Example 1:
Query: SELECT COUNT(*) FROM orders WHERE status = 'active'
Documentation:
- Name: Active Order Count
- Purpose: Returns total number of active orders
- Tables: orders
- Filters: status = 'active'
- Output: Single integer count

Example 2:
Query: SELECT department, AVG(salary) FROM employees GROUP BY department
Documentation:
- Name: Department Average Salary
- Purpose: Calculates mean salary for each department
- Tables: employees
- Filters: None
- Output: Department name and average salary per department

Now document this query:
Query: SELECT c.name, SUM(o.total_amount) as lifetime_value 
FROM customers c JOIN orders o ON c.id = o.customer_id 
WHERE o.order_date >= '2024-01-01' 
GROUP BY c.name HAVING SUM(o.total_amount) > 1000 
ORDER BY lifetime_value DESC LIMIT 20
```

**Show the output.** Point out how the model follows the exact format from the examples.

### Section 3: Chain-of-Thought (8 minutes)

**Instructor says:** "For complex reasoning, we ask the model to think step by step."

#### Demo 1.3: Cost Estimation

**Type this prompt:**

```
A BigQuery table has 200 million rows with 15 columns, 
averaging 800 bytes per row. A daily report query scans 
4 of the 15 columns and runs 3 times per day. BigQuery 
charges $6.25 per TB scanned.

Think through this step by step to estimate the monthly cost.
```

**Walk through the model's reasoning.** Verify each step on the whiteboard:

```
Step 1: Total table size = 200M * 800 bytes = 160 GB
Step 2: Columns scanned = 4/15 of data = 42.67 GB per query
Step 3: Daily scans = 42.67 GB * 3 = 128 GB/day
Step 4: Monthly scans = 128 GB * 30 = 3,840 GB = 3.84 TB
Step 5: Monthly cost = 3.84 TB * $6.25 = $24.00
```

**Compare with a direct question (no chain-of-thought):** Show that the direct answer may skip steps or make arithmetic errors.

### Section 4: Combining Techniques (5 minutes)

**Instructor says:** "In practice, you combine all these techniques."

**Type a combined prompt:**

```
You are a senior data engineer reviewing SQL for production deployment.

Here are examples of your review format:

Example:
Query: SELECT * FROM orders
Review:
- Issue: SELECT * pulls all columns, increasing cost
- Severity: MEDIUM
- Fix: Specify only needed columns
- Optimized: SELECT order_id, customer_id, amount FROM orders

Now review this query using the same format:
SELECT o.*, c.*, p.*
FROM orders o
CROSS JOIN customers c
JOIN products p ON 1=1
WHERE o.order_date > '2024-01-01'

Think step by step about the performance implications.
```

**This combines role, few-shot, and chain-of-thought.**

---

## Key Discussion Points

1. **When to use each technique**: Zero-shot for simple tasks, few-shot for format control, chain-of-thought for reasoning
2. **Iteration is normal**: First prompts rarely produce perfect results
3. **Constraints matter**: "Do not use subqueries" or "Output only SQL" dramatically improve usefulness
4. **Context is king**: The more relevant context you provide, the better the output

## Common Trainee Questions

- **Q: "Do I have to write long prompts every time?"**
  A: No. Start simple. Add detail only when the output is not what you need.

- **Q: "Which technique should I use by default?"**
  A: Start with zero-shot. Escalate to few-shot or chain-of-thought if needed.

- **Q: "Does this work the same across all models?"**
  A: The principles work across all models, but specific behaviors vary.

## Related Written Content

- [c215 - Prompt Engineering Introduction](../../content/1-Monday/c215-prompt-engineering-introduction.md)
- [c216 - Zero-Shot Prompting](../../content/1-Monday/c216-zero-shot-prompting.md)
- [c217 - Prompt Constraints](../../content/1-Monday/c217-prompt-constraints.md)
- [c218 - Fine-Tuning and Conditioning](../../content/1-Monday/c218-fine-tuning-conditioning.md)
- [c220 - Instructions and Guidelines](../../content/1-Monday/c220-instructions-guidelines.md)

## Transition

After this demo, trainees are ready for the Prompt Engineering Lab exercise (e021).
