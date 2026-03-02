# Demo: Python Project Setup

## Overview

This demo covers setting up a professional Python project with virtual environments, requirements.txt, and proper project structure. This is a **Hybrid** demo combining conceptual understanding with hands-on implementation.

**Estimated Time:** 30 minutes

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 10 minutes

### Open the Diagram

Open `diagrams/project-structure.mermaid` to visualize the standard Python project layout.

### Discussion Points

1. **Project Root:** Explain why we separate source code from configuration files.
2. **Virtual Environment:** Draw the isolation boundary between the project and system Python.
3. **Dependencies Flow:** Trace how requirements.txt connects to pip and the virtual environment.

### Key Questions for the Class

- "Why shouldn't we install packages to the system Python?"
- "What problems does a virtual environment solve?"
- "How do we share our project's dependencies with teammates?"

---

## Phase 2: The Code (Live Implementation)

**Time:** 20 minutes

### Step 1: Create Project Directory Structure

Open a terminal and create the project:

```bash
# Create project directory
mkdir my_python_project
cd my_python_project

# Create standard directories
mkdir src tests docs
touch README.md
touch .gitignore
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# Activate it (Mac/Linux)
# source venv/bin/activate
```

**Instructor Note:** Show the (venv) prefix in the terminal prompt.

### Step 3: Install Dependencies

```bash
# Upgrade pip first
pip install --upgrade pip

# Install some packages
pip install requests pytest

# Verify installation
pip list
```

### Step 4: Create requirements.txt

```bash
# Freeze current dependencies
pip freeze > requirements.txt

# Show the file
cat requirements.txt
```

**Discussion:** Explain pinned versions and why they matter for reproducibility.

### Step 5: Create .gitignore

Open `.gitignore` and add:

```gitignore
# Virtual environment
venv/
.venv/

# Python cache
__pycache__/
*.py[cod]
*$py.class
.pytest_cache/

# IDE settings
.vscode/
.idea/

# Distribution
dist/
build/
*.egg-info/
```

**Instructor Note:** Emphasize never committing the venv folder to Git.

### Step 6: Create Package Structure

```bash
# Create package
mkdir src/my_package
touch src/my_package/__init__.py
touch src/my_package/main.py
```

Open `src/my_package/__init__.py`:

```python
"""
This __init__.py file marks the 'my_package' directory as a Python package.
It is executed automatically when the package is imported.
"""

# Let's import the greet function so it's directly available from the package
from .main import greet

# Explicitly declare what is available to import
__all__ = ['greet']
```

Open `src/my_package/main.py`:

```python
"""Main module for the package."""


def greet(name):
    """Return a greeting message."""
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet("World"))
```

### Step 7: Demonstrate Deactivation and Reactivation

```bash
# Deactivate
deactivate

# Show pip list is now system Python
pip list

# Reactivate
venv\Scripts\activate

# Show our packages are back
pip list
```

### Step 8: Simulate Team Member Setup

```bash
# Pretend we're a new team member
# They would clone the repo, then:
pip install -r requirements.txt
```

---

## Wrap-Up Discussion

- **Reproducibility:** Anyone can recreate your exact environment.
- **Isolation:** Projects don't conflict with each other.
- **Collaboration:** requirements.txt is the contract for dependencies.

## Common Issues to Address

1. Forgetting to activate the virtual environment.
2. Installing packages globally instead of in venv.
3. Not updating requirements.txt after installing new packages.
