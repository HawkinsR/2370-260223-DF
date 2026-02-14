# Lab: Python Project Setup

## Overview

In this exercise, you will create a structured Python project from scratch, complete with virtual environment, dependency management, and custom modules.

**Mode:** Implementation (Code Lab)
**Estimated Time:** 2-3 hours
**Prerequisites:** Content c045-c053 (Modules, Project Structure, Virtual Environments, pip)

---

## Learning Objectives

By completing this exercise, you will be able to:

- Create and activate a Python virtual environment
- Structure a Python project with packages and modules
- Manage dependencies with pip and requirements.txt
- Create and import custom modules

---

## The Scenario

You are starting a new project for a **Task Manager CLI application**. Your team lead has asked you to set up the project structure following Python best practices. The application will eventually allow users to add, list, and complete tasks from the command line.

---

## Core Tasks

### Task 1: Create Project Structure (30 min)

Create the following directory structure:

```
task_manager/
    README.md
    .gitignore
    requirements.txt
    src/
        task_manager/
            __init__.py
            __main__.py
            cli.py
            models/
                __init__.py
                task.py
            utils/
                __init__.py
                validators.py
                formatters.py
    tests/
        __init__.py
        test_task.py
```

### Task 2: Set Up Virtual Environment (20 min)

1. Create a virtual environment named `venv` in the project root.
2. Activate the virtual environment.
3. Verify activation by checking which Python is being used.

### Task 3: Install and Track Dependencies (20 min)

1. Install the following packages:
   - `colorama` (for colored terminal output)
   - `pytest` (for testing)
2. Create a `requirements.txt` file with pinned versions.
3. Verify the packages are installed correctly.

### Task 4: Create the .gitignore File (15 min)

Create a `.gitignore` file that excludes:

- Virtual environment directories
- Python cache files
- IDE configuration folders
- Distribution/build files

### Task 5: Implement the Task Model (45 min)

In `src/task_manager/models/task.py`, create a `Task` class with:

- Attributes: `id`, `title`, `description`, `completed`, `created_at`
- Method: `mark_complete()` - marks the task as completed
- Method: `to_dict()` - returns task data as a dictionary
- Method: `__str__()` - returns a formatted string representation

### Task 6: Create Utility Functions (30 min)

In `src/task_manager/utils/validators.py`:

- `validate_title(title)` - ensures title is not empty and under 100 chars

In `src/task_manager/utils/formatters.py`:

- `format_task_list(tasks)` - formats a list of tasks for display
- `format_date(datetime_obj)` - formats datetime to readable string

### Task 7: Set Up Package Exports (20 min)

Configure the `__init__.py` files to properly export:

- `task_manager.models.Task`
- `task_manager.utils.validators.validate_title`
- `task_manager.utils.formatters.format_task_list`

### Task 8: Create Entry Point (30 min)

In `src/task_manager/__main__.py`, create a simple CLI that:

- Prints a welcome message
- Can be run with `python -m task_manager`

---

## Definition of Done

- [ ] Project structure matches the specification
- [ ] Virtual environment is created and requirements.txt exists
- [ ] .gitignore properly excludes non-essential files
- [ ] Task class is implemented with all required methods
- [ ] Utility functions work correctly
- [ ] Package can be run with `python -m task_manager`
- [ ] All imports work without errors

---

## Stretch Goals (Optional)

1. Add a `TaskManager` class that can add, list, and remove tasks
2. Implement JSON file persistence for tasks
3. Add command-line argument parsing with `argparse`
4. Add a `setup.py` or `pyproject.toml` for package installation

---

## Submission

1. Ensure all files are saved and working
2. Run `pip freeze > requirements.txt` to update dependencies
3. Test that the project runs: `python -m task_manager`
4. Prepare to demonstrate your project structure to the instructor
