# Instructor Demo: Copilot Workflow

## Demo ID: d036

## Overview

This live demo shows GitHub Copilot in action within VS Code. The instructor demonstrates inline code completion, Copilot Chat, slash commands, and the comment-to-code workflow for data engineering tasks.

## Demo Philosophy: Draw First, Code Second

Before opening VS Code, draw the Copilot interaction model:

```
                +------------------+
                |   Your Context   |
                | - Current file   |
                | - Open tabs      |
                | - Comments       |
                | - Function names |
                +--------+---------+
                         |
                         v
                +------------------+
                |   Copilot Model  |
                |   (Cloud API)    |
                +--------+---------+
                         |
                         v
                +------------------+
                | Ghost Text       |  Tab = Accept
                | Suggestions      |  Esc = Dismiss
                +------------------+
```

```
Copilot Features Map:
+-----------------------------------------------+
|  Inline Completion   |  Copilot Chat          |
|  (Tab to accept)     |  (Side panel)          |
|  - Single lines      |  - Ask questions       |
|  - Multi-line blocks |  - Explain code        |
|  - Full functions    |  - Generate from desc  |
+----------------------+------------------------+
|  Slash Commands      |  Inline Chat (Ctrl+I)  |
|  /explain            |  - Quick edits         |
|  /fix                |  - Refactor in place   |
|  /tests              |  - Generate in context |
|  /doc                |                        |
+----------------------+------------------------+
```

## Prerequisites

- VS Code with GitHub Copilot and Copilot Chat extensions installed
- Python extension installed
- An empty Python file open
- Screen shared with trainees

## Time Estimate

25-30 minutes

---

## Demo Script

### Section 1: Inline Code Completion (8 minutes)

**Instructor says:** "Let's see Copilot suggest code as we type. Watch the grey ghost text."

#### Demo 1: Comment-Driven Development

Create a new file `bigquery_utils.py`:

```python
# Step 1: Type this import
import pandas as pd
from google.cloud import bigquery

# Step 2: Type this comment and PAUSE
# Function to connect to BigQuery and run a query, 
# returning results as a DataFrame
```

**Wait for Copilot to suggest the function.** Accept with Tab.

**Instructor says:** "Notice how the comment drove the suggestion. Clear comments = better suggestions."

#### Demo 2: Pattern Recognition

```python
# Step 3: Type the first function manually
def check_null_values(df: pd.DataFrame, column: str) -> int:
    """Count null values in a column."""
    return df[column].isnull().sum()

# Step 4: Start typing the next function
def check_duplicate_values(
```

**Copilot should recognize the pattern and suggest a similar function.**

**Instructor says:** "Copilot noticed the pattern from the first function and suggested a consistent follow-up. This is pattern recognition in action."

### Section 2: Copilot Chat (8 minutes)

**Instructor says:** "Now let's use Copilot Chat for more complex requests."

#### Demo 3: Generate from Description

Open Copilot Chat panel (Ctrl+Shift+I). Type:

```
Write a Python data validation class that checks a 
pandas DataFrame for:
1. Null values in specified required columns
2. Duplicate rows based on a key column
3. Values within expected ranges for numeric columns
4. Date columns not in the future

Return results as a list of dictionaries with 
check_name, status (PASS/FAIL), and details.
```

**Review the generated code together with trainees. Point out:**

- Is the class structure sensible?
- Are there any bugs?
- What would you change?

#### Demo 4: Explain Existing Code

Select a complex piece of code (or paste one) and use `/explain`:

```python
# Paste or type this, then select it and use /explain
result = (
    df.groupby('customer_id')
    .agg(
        order_count=('order_id', 'count'),
        total_spend=('amount', 'sum'),
        last_order=('order_date', 'max'),
        avg_order=('amount', 'mean')
    )
    .assign(
        days_since=lambda x: (pd.Timestamp.now() - x['last_order']).dt.days,
        value_segment=lambda x: pd.cut(x['total_spend'], bins=[0, 100, 500, float('inf')], labels=['Low', 'Medium', 'High'])
    )
    .reset_index()
)
```

**Show the explanation Copilot provides.**

### Section 3: Slash Commands (5 minutes)

#### Demo 5: /tests

Select the `check_null_values` function. Use `/tests`.

**Show the generated test cases.** Discuss:

- Are the test cases comprehensive?
- What edge cases are missing?
- Would you add any tests?

#### Demo 6: /doc

Select a function without a docstring. Use `/doc`.

**Show the generated documentation.** Point out how Copilot infers parameter purposes from names.

### Section 4: Inline Chat (Ctrl+I) (4 minutes)

#### Demo 7: Quick Refactor

Select a block of code. Press Ctrl+I and type:

```
Refactor this to use a dictionary comprehension instead of the for loop
```

**Show the refactored code appearing inline.**

#### Demo 8: Add Error Handling

Select a function. Press Ctrl+I and type:

```
Add try-except error handling with logging
```

**Show how Copilot adds error handling in place.**

---

## Key Discussion Points

1. **Comments are prompts**: Clear comments drive better inline suggestions
2. **Review everything**: Copilot is fast but not always correct
3. **Multiple suggestion sources**: Inline, chat, slash commands, and inline chat each serve different purposes
4. **Context matters**: Keep related files open to improve suggestion quality
5. **Keyboard shortcuts**: Tab (accept), Esc (dismiss), Alt+] (next suggestion)

## Common Trainee Questions

- **Q: "Is Copilot reading all my files?"**
  A: It uses the current file and open tabs as context, but does not scan your entire hard drive as context.

- **Q: "Can I use this for SQL too?"**
  A: Yes. Create a `.sql` file and Copilot will suggest SQL completions.

- **Q: "What if Copilot keeps suggesting wrong things?"**
  A: Dismiss with Esc, type more code or a clearer comment, and try again. The more context you provide, the better the suggestions.

## Related Written Content

- [c233 - Copilot Overview](../../content/3-Wednesday/c233-copilot-overview.md)
- [c234 - IDE Integration](../../content/3-Wednesday/c234-ide-integration.md)
- [c235 - AI Code Generation](../../content/3-Wednesday/c235-ai-code-generation.md)
- [c232 - AI Pair Programming](../../content/3-Wednesday/c232-ai-pair-programming.md)

## Transition

After this demo, trainees are ready for the AI Pair Programming exercise (e023).
