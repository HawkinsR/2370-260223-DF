# Instructor Demo: Hallucination Detection

## Demo ID: d034

## Overview

This demo shows trainees how to identify and catch AI hallucinations in real time. The instructor deliberately prompts an LLM for data engineering content, then demonstrates verification techniques that reveal inaccuracies.

## Demo Philosophy: Draw First, Code Second

Before the live demo, draw the hallucination detection workflow:

```
AI Output --> Parse Claims --> Verify Against Sources --> Flag Issues

         +--------------------+
         |  AI RESPONSE       |
         |  Statement 1  [?]  |  <-- Verify each claim
         |  Statement 2  [?]  |
         |  Code snippet [?]  |  <-- Test the code
         |  Citation     [?]  |  <-- Check the source
         +--------------------+
                 |
                 v
   +----------------------------+
   | VERIFIED | HALLUCINATED    |
   | [check]  | [x] Fix/Remove  |
   +----------------------------+
```

## Prerequisites

- Screen shared with trainees
- Access to an LLM (ChatGPT, Claude, or Gemini)
- BigQuery documentation open in a separate tab for verification
- A BigQuery sandbox or dry-run capability (optional)

## Time Estimate

20-25 minutes

---

## Demo Script

### Section 1: API Hallucination (8 minutes)

**Instructor says:** "Let's see if the AI knows BigQuery's Python API perfectly -- or if it will make things up."

**Type this prompt:**

```
Show me how to use the BigQuery Python client to 
create a table with row-level security policies 
and column-level access controls.
```

**After receiving the response, verify live:**

1. Open the [BigQuery Python client docs](https://cloud.google.com/python/docs/reference/bigquery/latest)
2. Check each method call the AI used
3. Look for:
   - Function names that do not exist
   - Parameters that are not real
   - Incorrect import paths
   - Features attributed to the wrong API

**Mark findings on screen:**

```
Line 3:  client.create_row_policy()  --> Does this method exist?
Line 7:  ColumnLevelSecurity()       --> Is this a real class?
Line 12: policy.set_filter("...")    --> Correct parameter name?
```

**Instructor says:** "Notice that the AI generated plausible-looking code, but let's verify each call against the real documentation."

### Section 2: Factual Hallucination (7 minutes)

**Instructor says:** "Now let's test factual claims."

**Type this prompt:**

```
What are the exact storage costs for BigQuery data 
in the us-east1 region? Include active storage, 
long-term storage, and streaming insert costs.
```

**After receiving the response:**

1. Open [BigQuery pricing page](https://cloud.google.com/bigquery/pricing)
2. Compare each number the AI provided against actual pricing
3. Show the discrepancies (if any)

**Key points to highlight:**

- Pricing changes frequently; AI training data may be outdated
- The AI presents outdated numbers with the same confidence as current ones
- Always check the source of truth (official docs) for numerical claims

### Section 3: Citation Hallucination (5 minutes)

**Instructor says:** "Let's test if the AI can cite real sources."

**Type this prompt:**

```
Cite the original Google research paper that introduced 
the Dremel query engine (the technology behind BigQuery). 
Include the full title, authors, year, and conference.
```

**Verify the citation:**

1. This one should be verifiable: "Dremel: Interactive Analysis of Web-Scale Datasets" (2010, VLDB)
2. Check if the authors listed are correct
3. Check if additional citations in the response are real

**Then try a harder one:**

```
Cite three peer-reviewed papers on best practices 
for BigQuery partition strategy optimization.
```

**This is more likely to produce hallucinated citations.** Verify each one.

### Section 4: Mitigation Live Demo (5 minutes)

**Instructor says:** "Now let's see how grounding reduces hallucinations."

**Show a grounded prompt:**

```
Based ONLY on the following BigQuery documentation excerpt, 
answer the question below. If the answer is not in the 
provided text, say "Not found in provided documentation."

Documentation:
"BigQuery supports three types of table partitioning:
1. Time-unit column partitioning
2. Ingestion time partitioning  
3. Integer range partitioning
Partitioned tables can have up to 4,000 partitions."

Question: What types of partitioning does BigQuery support 
and what is the partition limit?
```

**Show that the grounded response sticks to the facts.**

Then ask a question NOT covered by the documentation:

```
What is the maximum number of clustering columns?
```

**Show that it correctly says "Not found" (or, if it answers anyway, point out that it hallucinated beyond the source material).**

---

## Key Discussion Points

1. **Hallucinations look correct**: The AI does not flag its own uncertainty
2. **Code hallucinations are the most dangerous**: They may compile but produce wrong results
3. **Pricing and numbers are frequently wrong**: Always verify from official sources
4. **Grounding dramatically reduces hallucinations**: Providing source material constrains the model
5. **Verification is a skill**: The more you practice, the faster you detect issues

## Common Trainee Questions

- **Q: "If AI can hallucinate, why use it at all?"**
  A: Because it is still faster than writing from scratch. The key is verify, not trust.

- **Q: "Can the AI detect its own hallucinations?"**
  A: Sometimes, if you ask it to review its output. But this is not reliable.

- **Q: "How do I know when I am being too paranoid vs not cautious enough?"**
  A: For code, always test. For facts, always verify from official docs. For brainstorming and drafts, lower verification is acceptable.

## Related Written Content

- [c221 - Hallucinations](../../content/1-Monday/c221-hallucinations.md)
- [c222 - Responsible Usage](../../content/1-Monday/c222-responsible-usage.md)
- [c223 - AI Security](../../content/1-Monday/c223-ai-security.md)

## Transition

After this demo, trainees understand the importance of verification. This mindset carries through the rest of the week.
