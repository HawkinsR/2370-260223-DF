# Instructor Demo: AI-Assisted Documentation

## Demo ID: d037

## Overview

This demo shows how to use AI tools to generate documentation from existing code. The instructor demonstrates generating READMEs, docstrings, data dictionaries, and inline comments, with a focus on the review-and-refine workflow.

## Demo Philosophy: Draw First, Code Second

Draw the documentation generation workflow:

```
+------------------+       +------------------+
|  Existing Code   |  -->  |  AI Tool         |
|  (No docs)       |       |  (Generate docs) |
+------------------+       +--------+---------+
                                    |
                                    v
                           +------------------+
                           |  Draft Docs      |
                           |  (AI output)     |
                           +--------+---------+
                                    |
                                    v
                           +------------------+
                           |  Human Review    |
                           |  + Add context   |
                           |  + Fix errors    |
                           |  + Add "why"     |
                           +--------+---------+
                                    |
                                    v
                           +------------------+
                           |  Final Docs      |
                           |  (Production)    |
                           +------------------+
```

**Key insight to draw:** "AI generates the WHAT. Humans add the WHY."

## Prerequisites

- VS Code with Copilot
- A Python file with undocumented functions (prepare in advance or create live)
- Screen shared with trainees

## Time Estimate

20-25 minutes

---

## Demo Script

### Section 1: Generating Docstrings (7 minutes)

**Instructor says:** "Let's start with the most common documentation task -- adding docstrings to existing functions."

#### Prepare This Code (undocumented)

```python
import pandas as pd
from datetime import datetime, timedelta

def process_daily_sales(raw_df, cutoff_days=90):
    df = raw_df.copy()
    df['sale_date'] = pd.to_datetime(df['sale_date'])
    cutoff = datetime.now() - timedelta(days=cutoff_days)
    df = df[df['sale_date'] >= cutoff]
    df = df.dropna(subset=['product_id', 'amount'])
    df['amount'] = df['amount'].clip(lower=0)
    df['month'] = df['sale_date'].dt.to_period('M')
    summary = df.groupby(['month', 'product_id']).agg(
        total_sales=('amount', 'sum'),
        transaction_count=('amount', 'count'),
        avg_sale=('amount', 'mean')
    ).reset_index()
    return summary
```

**Live demo steps:**

1. Select the entire function
2. Use Copilot Chat: `/doc`
3. Show the generated docstring
4. **Review together:**
   - Does it describe the parameters correctly?
   - Does it describe the return value?
   - Is the description accurate?
5. **Add human context:**
   - WHY the cutoff is 90 days (business decision)
   - WHY negative amounts are clipped to zero
   - WHAT downstream processes consume this output

### Section 2: Generating a README (8 minutes)

**Instructor says:** "Now let's generate a README for an entire project."

**In Copilot Chat, type:**

```
Generate a README.md for a Python ETL project with 
this structure:

etl_sales/
  extract.py    - Extracts from REST API
  transform.py  - Cleans and aggregates data
  load.py       - Loads to BigQuery
  config.py     - Configuration settings
  main.py       - Pipeline orchestrator
  requirements.txt
  
The pipeline runs daily, extracts sales data from a 
Salesforce API, transforms it with pandas, and loads 
to BigQuery dataset analytics.daily_sales.

Include: Overview, Setup, Usage, Configuration, 
Project Structure, and Troubleshooting sections.
```

**Show the generated README.** Point out:

- AI generates a solid structure
- Setup instructions may need adjustment for your specific environment
- Configuration section needs real environment variable names
- Troubleshooting section is generic -- add real issues your team encounters

**Edit live** to add one or two team-specific details.

### Section 3: Data Dictionary from SQL (5 minutes)

**Instructor says:** "Data dictionaries are tedious but essential. AI makes them practical."

**Type this into Copilot Chat:**

```
Generate a data dictionary in markdown table format 
for this BigQuery table:

CREATE TABLE analytics.dim_customer (
  customer_key INT64 NOT NULL,
  customer_id STRING NOT NULL,
  first_name STRING,
  last_name STRING,
  email STRING,
  city STRING,
  state STRING,
  country STRING DEFAULT 'US',
  loyalty_tier STRING,
  total_lifetime_value NUMERIC,
  first_purchase_date DATE,
  last_purchase_date DATE,
  is_active BOOL,
  effective_from TIMESTAMP NOT NULL,
  effective_to TIMESTAMP NOT NULL,
  is_current BOOL NOT NULL
);

Include columns: Name, Type, Nullable, Description, 
Example Value, Business Notes
```

**Show output.** Review:

- Are descriptions accurate?
- Are example values realistic?
- Add business context (e.g., "loyalty_tier values align with CRM system tiers: Bronze, Silver, Gold, Platinum")

### Section 4: Inline Comments (5 minutes)

**Instructor says:** "Finally, let's add inline comments to complex code."

**Paste a complex SQL query and ask Copilot Chat:**

```
Add clear inline comments to this SQL query explaining 
each section. The audience is a junior data engineer 
new to the project.

WITH daily_metrics AS (
  SELECT 
    DATE(event_timestamp) AS metric_date,
    user_id,
    COUNT(*) AS events,
    COUNT(DISTINCT session_id) AS sessions,
    SUM(IF(event_type = 'purchase', 1, 0)) AS purchases
  FROM analytics.user_events
  WHERE event_timestamp >= DATE_SUB(CURRENT_DATE(), INTERVAL 30 DAY)
  GROUP BY 1, 2
),
user_segments AS (
  SELECT user_id,
    CASE 
      WHEN SUM(purchases) >= 5 THEN 'Power Buyer'
      WHEN SUM(purchases) >= 1 THEN 'Buyer'
      WHEN SUM(sessions) >= 10 THEN 'Engaged'
      ELSE 'Casual'
    END AS segment
  FROM daily_metrics
  GROUP BY 1
)
SELECT segment, COUNT(*) AS user_count
FROM user_segments
GROUP BY 1
ORDER BY user_count DESC
```

**Show the commented version.** Discuss quality of comments.

---

## Key Discussion Points

1. **AI generates the skeleton; humans add the soul**: Business context, decisions, and caveats come from you
2. **Write docs alongside code changes**: Generate docs when the code is fresh, not weeks later
3. **Templates improve consistency**: Create prompt templates your team reuses
4. **Documentation is not optional**: AI makes it fast enough to be routine

## Common Trainee Questions

- **Q: "Won't the docs become outdated?"**
  A: Yes, if you do not update them. Regenerate affected docs when code changes.

- **Q: "Should I trust AI-generated descriptions of my own code?"**
  A: Review them. AI describes WHAT the code does well. It cannot describe WHY you made certain decisions.

## Related Written Content

- [c236 - AI Documentation](../../content/3-Wednesday/c236-ai-documentation.md)
- [c235 - AI Code Generation](../../content/3-Wednesday/c235-ai-code-generation.md)

## Transition

This demo prepares trainees for using AI documentation in their collaborative project (e023).
