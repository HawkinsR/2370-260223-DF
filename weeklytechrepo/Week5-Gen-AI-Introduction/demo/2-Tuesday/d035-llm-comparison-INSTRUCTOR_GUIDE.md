# Instructor Demo: LLM Comparison

## Demo ID: d035

## Overview

This demo provides a side-by-side comparison of different LLMs responding to the same prompts. The instructor shows how model choice affects output quality for data engineering tasks, helping trainees understand when to use which model.

## Demo Philosophy: Draw First, Code Second

Before opening any AI tools, draw the comparison framework:

```
+----------------------------------------------------+
|               SAME PROMPT                          |
|                                                    |
|  +-----------+  +-----------+  +-----------+      |
|  |  Model A  |  |  Model B  |  |  Model C  |      |
|  |           |  |           |  |           |      |
|  | Output A  |  | Output B  |  | Output C  |      |
|  +-----------+  +-----------+  +-----------+      |
|       |              |              |              |
|       v              v              v              |
|  +------------------------------------------+     |
|  |  EVALUATION RUBRIC                        |     |
|  |  Accuracy | Speed | Format | Safety       |     |
|  +------------------------------------------+     |
+----------------------------------------------------+
```

## Prerequisites

- Access to at least 2 LLMs (e.g., ChatGPT + Claude, or ChatGPT + Gemini)
- Two browser windows side by side
- Screen shared with trainees

## Time Estimate

20-25 minutes

---

## Demo Script

### Section 1: SQL Generation Comparison (8 minutes)

**Instructor says:** "Let's give the same SQL challenge to different models and compare the results."

**Submit this exact prompt to both models simultaneously:**

```
Write a BigQuery SQL query that performs RFM 
(Recency, Frequency, Monetary) customer segmentation.

Table: analytics.orders
Columns:
- order_id (INT64)
- customer_id (INT64)  
- order_date (DATE)
- total_amount (NUMERIC)

Requirements:
- Calculate days since last order (Recency)
- Count total orders (Frequency)
- Sum total amount (Monetary)
- Assign 1-5 scores using NTILE for each metric
- Concatenate into a 3-digit RFM segment
- Order by monetary score descending
```

**Compare the outputs:**

| Aspect | Model A | Model B |
| ------ | ------- | ------- |
| Correct syntax? | | |
| Used NTILE correctly? | | |
| Handled date functions properly (BigQuery-specific)? | | |
| Code formatting and readability? | | |
| Comments included? | | |
| Would this run as-is? | | |

**Key learning:** "Notice that both models may produce valid SQL but with different approaches. Model A might use CTEs while Model B uses subqueries. Neither is wrong, but one may be more readable or performant."

### Section 2: Explanation Quality (7 minutes)

**Instructor says:** "Now let's compare how they explain complex concepts."

**Submit to both:**

```
Explain how BigQuery's columnar storage format 
(Capacitor) affects query performance and cost. 
Include a simple diagram or visualization in your 
explanation. Target audience: junior data engineers 
who know SQL but are new to cloud data warehouses.
```

**Compare:**

| Aspect | Model A | Model B |
| ------ | ------- | ------- |
| Accuracy of technical details | | |
| Appropriate for target audience | | |
| Included a diagram/visualization? | | |
| Clear and engaging writing | | |
| Length (too short, right, too long) | | |

### Section 3: Error Handling (5 minutes)

**Instructor says:** "Let's see how each model handles an ambiguous or tricky prompt."

**Submit to both:**

```
Fix this query:
SELECT * FROM orders WHERE date = yesterday
```

**Compare:**

- Does the model ask clarifying questions?
- Does it assume BigQuery, PostgreSQL, or another dialect?
- How does it handle the word "yesterday"?
- Does it address the `SELECT *` anti-pattern?

### Section 4: Model Strengths Summary (5 minutes)

**Draw on the whiteboard:**

```
Model Strengths (General Patterns):

ChatGPT/GPT-4:
  + Strong general reasoning
  + Large ecosystem
  - Can be verbose
  
Claude:
  + Excellent instruction following
  + Very long contexts
  - Can be overly cautious
  
Gemini:
  + Google ecosystem integration
  + Multimodal capabilities
  - Varies by model version
```

**Instructor says:** "The best model depends on your task. For code generation, I often find [X] works well. For long document analysis, [Y] excels. For quick questions, [Z] is fastest. Your mileage may vary -- and that's why critical evaluation is a skill."

---

## Key Discussion Points

1. **No single best model**: Each has strengths for different tasks
2. **Consistency varies**: The same prompt can produce different quality across runs
3. **Dialect awareness**: Not all models default to BigQuery SQL -- specify explicitly
4. **Evaluation is subjective but measurable**: Use rubrics to make comparisons systematic
5. **Models evolve rapidly**: Today's comparison may be outdated in months

## Common Trainee Questions

- **Q: "Which model should I just use for everything?"**
  A: For most data engineering tasks, any major model (GPT-4, Claude, Gemini) works well. Pick one, learn it well, and know when to try an alternative.

- **Q: "Are free tiers good enough?"**
  A: For learning and simple tasks, yes. For production-quality output, paid tiers are generally more reliable.

- **Q: "Should I use multiple models for the same task?"**
  A: Not routinely. But for critical tasks (production SQL, architecture decisions), getting a second opinion from a different model can catch errors.

## Related Written Content

- [c224 - LLM Fundamentals](../../content/2-Tuesday/c224-llm-fundamentals.md)
- [c225 - LLM Landscape](../../content/2-Tuesday/c225-llm-landscape.md)
- [c226 - LLM Use Cases](../../content/2-Tuesday/c226-llm-use-cases.md)
- [c227 - LLM Best Practices](../../content/2-Tuesday/c227-llm-best-practices.md)

## Transition

After this demo, trainees have seen firsthand how different models handle the same tasks. This prepares them for the LLM Evaluation exercise (e022).
