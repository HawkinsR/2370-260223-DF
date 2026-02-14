# Example Solutions: Git Basics

These are example solutions for the e001 Git Basics exercise.

---

## Solution: Initialize a Repository

```bash
# Create project directory
mkdir my-first-repo
cd my-first-repo

# Initialize git repository
git init

# Verify initialization
ls -la .git
```

---

## Solution: Configure Git Identity

```bash
# Set user name
git config user.name "Your Name"

# Set user email
git config user.email "your.email@example.com"

# Verify configuration
git config --list
```

---

## Solution: Create and Stage Files

```bash
# Create a README file
echo "# My First Repository" > README.md
echo "This is my first Git project." >> README.md

# Check status
git status

# Stage the file
git add README.md

# Check status again
git status
```

---

## Solution: Make First Commit

```bash
# Commit with descriptive message
git commit -m "Initial commit: Add README with project description"

# View commit history
git log --oneline
```

---

## Solution: Create and Switch Branches

```bash
# Create a new branch
git branch feature-greeting

# Switch to the new branch
git checkout feature-greeting

# Or do both in one command
git checkout -b feature-greeting

# Verify current branch
git branch
```

---

## Solution: Make Changes on a Branch

```bash
# Create a new file on the feature branch
echo "print('Hello, World!')" > greeting.py

# Stage and commit
git add greeting.py
git commit -m "Add greeting.py with hello world message"

# View log to see commits
git log --oneline --all
```

---

## Solution: Merge Branches

```bash
# Switch back to main branch
git checkout main

# Merge the feature branch
git merge feature-greeting

# View the result
git log --oneline --graph
```

---

## Solution: View Differences

```bash
# Modify a file
echo "print('Goodbye, World!')" >> greeting.py

# View unstaged changes
git diff

# Stage changes
git add greeting.py

# View staged changes
git diff --staged

# Commit the changes
git commit -m "Add goodbye message to greeting.py"
```

---

## Solution: Using .gitignore

```bash
# Create .gitignore file
cat > .gitignore << EOF
# Python
__pycache__/
*.pyc
*.pyo
.env

# IDE
.vscode/
.idea/

# OS files
.DS_Store
Thumbs.db
EOF

# Stage and commit
git add .gitignore
git commit -m "Add .gitignore for Python project"
```

---

## Complete Repository Structure

After completing all exercises, your repository should look like:

```
my-first-repo/
    .git/
    .gitignore
    README.md
    greeting.py
```

With a commit history similar to:

```
* abc1234 Add .gitignore for Python project
* def5678 Add goodbye message to greeting.py
* ghi9012 Add greeting.py with hello world message
* jkl3456 Initial commit: Add README with project description
```
