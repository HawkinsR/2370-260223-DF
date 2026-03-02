# Jupyter Notebooks: A Guide for Terminal-First Developers

## What Is a Jupyter Notebook?

Think of a notebook as a **document that can run code**. If a `.py` file is like a bash script (top-to-bottom execution), a notebook is more like an interactive terminal session that you can **save, share, and replay** — with rich output (tables, charts, formatted text) embedded inline.

The file format is `.ipynb` (IPython Notebook). Under the hood, it's just JSON containing an ordered list of **cells**. Each cell is either:

- **Code cell** — runs Python (or SQL, bash, etc.) and displays output directly below
- **Markdown cell** — renders formatted text, headers, images, equations

```
┌──────────────────────────────────────────────────┐
│ [Markdown Cell]                                  │
│ # Data Cleaning Pipeline                         │
│ This notebook loads raw CSV data and prepares it │
│ for analysis.                                    │
├──────────────────────────────────────────────────┤
│ [Code Cell]  In [1]:                             │
│ import pandas as pd                              │
│ df = pd.read_csv("sales_data.csv")               │
│ df.head()                                        │
│                                                  │
│ Out [1]:                                         │
│ ┌────┬──────────┬────────┬──────────┐            │
│ │    │ customer │ amount │ date     │            │
│ ├────┼──────────┼────────┼──────────┤            │
│ │ 0  │ Alice    │ 150.00 │ 2024-01  │            │
│ │ 1  │ Bob      │ 230.50 │ 2024-01  │            │
│ └────┴──────────┴────────┴──────────┘            │
├──────────────────────────────────────────────────┤
│ [Code Cell]  In [2]:                             │
│ df["amount"].plot(kind="bar")                    │
│                                                  │
│ Out [2]:                                         │
│ ┌─────────────────────────┐                      │
│ │  █████                  │                      │
│ │  █████  ████████████    │                      │
│ │  Alice     Bob          │                      │
│ └─────────────────────────┘                      │
└──────────────────────────────────────────────────┘
```

## Bash Analogy

| Bash Concept | Notebook Equivalent |
|---|---|
| Terminal session | The running notebook (kernel) |
| Running a command | Executing a code cell (Shift+Enter) |
| Command history | The ordered cells (saved to file) |
| `echo` output | Cell output (but richer: tables, charts, HTML) |
| `.bashrc` / env variables | First cell(s) with imports and config |
| Piping (`cmd1 \| cmd2`) | Variables persist across cells — output of cell 1 is available in cell 2 |
| `script.sh` | `.ipynb` file (but interactive and visual) |
| `#!/bin/bash` | Kernel selection (Python 3, R, Julia, etc.) |

## Key Mental Model: Cells Share State

This is the biggest difference from scripts. In bash, each command runs in sequence. In notebooks, cells share the **same Python process (kernel)**, but you can run them **in any order**:

```python
# Cell 1
x = 10

# Cell 2
y = x * 2    # Works because x exists in the kernel

# Cell 3
print(y)     # Output: 20
```

You can re-run Cell 1, skip Cell 2, jump to Cell 3 — the kernel remembers whatever was last executed. This is powerful for exploration, but it's also the #1 source of confusion: **cell execution order matters, not cell position.**

## Installation and Setup

### Option 1: VS Code (Recommended)

If you already use VS Code, this is the lowest-friction path:

```bash
# Install the Jupyter extension in VS Code
# (or it installs automatically when you open a .ipynb file)

# Install Jupyter in your Python environment
pip install jupyter notebook ipykernel
```

Then just create a file with the `.ipynb` extension, or run the command palette: `Jupyter: Create New Blank Notebook`.

VS Code renders notebooks natively — you never leave your editor.

### Option 2: Classic Jupyter (Browser-Based)

```bash
pip install jupyter notebook

# Launch the notebook server
jupyter notebook
# Opens http://localhost:8888 in your browser
```

This is the "traditional" way. It runs a local web server and you work in the browser. The interface is similar to VS Code's but browser-native.

### Option 3: JupyterLab (Modern Browser-Based)

```bash
pip install jupyterlab

jupyter lab
# Opens http://localhost:8888/lab
```

JupyterLab is the next-gen interface — tabbed editing, file browser, terminal, all in the browser. Think of it as the "VS Code of Jupyter."

## Essential Keyboard Shortcuts

Notebooks have two modes (similar to Vim):

### Command Mode (press `Esc` — cursor not in any cell)

| Shortcut | Action |
|---|---|
| `A` | Insert cell **A**bove |
| `B` | Insert cell **B**elow |
| `DD` | **D**elete cell |
| `M` | Convert cell to **M**arkdown |
| `Y` | Convert cell to code (p**Y**thon) |
| `↑` / `↓` | Navigate between cells |

### Edit Mode (press `Enter` — cursor inside a cell)

| Shortcut | Action |
|---|---|
| `Shift+Enter` | Run cell, move to next |
| `Ctrl+Enter` | Run cell, stay in place |
| `Alt+Enter` | Run cell, insert new cell below |
| `Tab` | Autocomplete / indent |
| `Shift+Tab` | Show function signature/docs |

## The Kernel: Your Python Process

The **kernel** is the Python process that executes your code. Think of it like a bash shell session:

```bash
# Bash equivalent of kernel operations:
# Start kernel    →  opening a new terminal
# Restart kernel  →  exec bash (fresh environment)
# Interrupt       →  Ctrl+C
# Shutdown        →  exit
```

**When to restart the kernel:**

- Your notebook is in a weird state (ran cells out of order)
- You changed a module you imported (need to re-import)
- Memory is bloated from large datasets

`Kernel → Restart & Run All` is the "clean build" — equivalent to `python script.py` from scratch.

## Magic Commands (Notebook Superpowers)

Notebooks have **magic commands** (prefixed with `%` or `%%`) that extend beyond Python. These will feel familiar from bash:

### Line Magics (`%`)

```python
%pwd              # Print working directory (like pwd)
%ls               # List files (like ls)
%cd /path/to/dir  # Change directory
%time x = sum(range(1000000))   # Time a single line
%who              # List variables (like set in bash)
%env              # Show environment variables
```

### Cell Magics (`%%`)

```python
%%bash
# Run an entire cell as a bash script!
echo "Hello from bash"
ls -la
grep -r "pattern" .
```

```python
%%timeit
# Benchmark a cell (runs it many times for average)
sorted([3, 1, 2])
```

```python
%%writefile script.py
# Write cell contents to a file
def hello():
    print("Hello, world!")
```

### Shell Commands (`!`)

```python
# Run any shell command inline
!pip install pandas
!cat data.csv | head -5
!git status

# Capture output into a Python variable
files = !ls *.csv
print(files)
```

## The `.ipynb` File Format

Under the hood, a notebook is a JSON file:

```json
{
  "cells": [
    {
      "cell_type": "markdown",
      "source": ["# My Analysis\n", "Loading data..."]
    },
    {
      "cell_type": "code",
      "source": ["import pandas as pd\n", "df = pd.read_csv('data.csv')"],
      "outputs": [{ "output_type": "execute_result", "data": {...} }],
      "execution_count": 1
    }
  ],
  "metadata": {
    "kernelspec": { "display_name": "Python 3", "language": "python" }
  }
}
```

**Git implications:**

- Notebooks contain output (images, tables) in the JSON → large diffs
- Best practice: **clear outputs before committing** (`Cell → All Output → Clear`)
- Tools like `nbstripout` can auto-clear outputs on commit

## When to Use Notebooks vs Scripts

| Use a Notebook When... | Use a `.py` Script When... |
|---|---|
| Exploring data interactively | Building production pipelines |
| Prototyping and experimenting | Writing reusable modules/packages |
| Teaching or demonstrating concepts | Running scheduled jobs (cron, Airflow) |
| Creating visual reports with charts | Writing tests (pytest) |
| Documenting analysis with narrative | Building CLI tools |
| Quick ad-hoc data inspection | Anything that runs unattended |

## Practical Example: Bash Workflow vs Notebook Workflow

### The Bash Way

```bash
# Inspect a CSV
head -5 sales.csv
wc -l sales.csv
cut -d',' -f3 sales.csv | sort -n | tail -5

# Process it
python clean_data.py sales.csv > cleaned.csv
python analyze.py cleaned.csv > report.txt
cat report.txt
```

### The Notebook Way

```python
# Cell 1: Load and inspect
import pandas as pd
df = pd.read_csv("sales.csv")
print(f"{len(df)} rows")
df.head()

# Cell 2: Explore
df.describe()     # Summary statistics
df.info()         # Column types, null counts

# Cell 3: Clean
df = df.dropna(subset=["amount"])
df["date"] = pd.to_datetime(df["date"])
df.head()         # Verify the cleaning worked

# Cell 4: Analyze and visualize
df.groupby("region")["amount"].sum().plot(kind="bar", title="Sales by Region")

# Cell 5: Export
df.to_csv("cleaned.csv", index=False)
```

The notebook version is more verbose, but each step is **visible, inspectable, and reproducible**. You can tweak Cell 3 and re-run just that cell without re-running the whole pipeline.

## Tips for Bash Veterans

1. **You can still use the terminal.** Notebooks supplement your workflow; they don't replace it. Use `!` commands freely.

2. **Think of notebooks as lab journals**, not production code. Explore in a notebook, then extract the working code into `.py` files.

3. **Cell execution order is your new "gotcha."** If something seems broken, try `Kernel → Restart & Run All` — the notebook equivalent of "have you tried turning it off and on again."

4. **Markdown cells are your comments.** Instead of `# comment` scattered through code, you can write full paragraphs with headers, lists, and images between code cells.

5. **VS Code gives you the best of both worlds** — notebooks, terminal, file editor, and git all in one window. You don't have to leave your comfort zone to use notebooks.
