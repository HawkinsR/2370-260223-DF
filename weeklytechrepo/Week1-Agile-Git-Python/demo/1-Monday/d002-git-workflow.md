# d002: Demo - Git Workflow

## Overview

**Topic:** Git Version Control Workflow  
**Type:** Hybrid (Component A + Component B)  
**Time:** 30-35 minutes  
**Prerequisites:** Written content c010-source-control-management.md through c013-git-commit-branch-merge-push-pull.md

## Learning Objectives

By the end of this demo, trainees will be able to:

- Initialize a Git repository
- Stage and commit changes
- Create and switch branches
- Merge branches
- Push to a remote repository

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 10 minutes

### Setup

1. Open `diagrams/git-workflow.mermaid` or draw on whiteboard.
2. Trace the flow from working directory to remote.

### Talking Points

**The Three Areas:**

- "Git has three main areas: Working Directory, Staging Area, and Repository."
- "Changes flow: Edit -> Stage -> Commit"

**Branching:**

- "Branches let us work on features without affecting the main code."
- "Think of branches as parallel timelines."

### Diagram Walkthrough

```
Working Directory  -->  Staging Area  -->  Local Repo  -->  Remote Repo
     (edit)           (git add)         (git commit)      (git push)
```

### Discussion Prompt
>
> "Why do you think we have a staging area instead of committing directly?"

Expected insight: It lets us choose exactly what to include in each commit, keeping commits focused and meaningful.

---

## Phase 2: The Code (Live Implementation)

**Time:** 20-25 minutes

### Step 1: Initialize Repository

```bash
# Create project folder
mkdir my-first-project
cd my-first-project

# Initialize Git
git init

# Show what was created
ls -la .git
```

**Talking Point:** "The .git folder is where Git stores all version history. Never delete this folder."

### Step 2: First Commit

```bash
# Create a file
echo "# My First Project" > README.md

# Check status
git status

# Stage the file
git add README.md

# Check status again
git status

# Commit
git commit -m "Initial commit: Add README"

# View history
git log --oneline
```

**Talking Point:** "Notice how git status changes after each step. This is your compass."

### Step 3: Create a Branch

```bash
# Create and switch to new branch
git checkout -b feature/add-description

# Or with newer Git:
git switch -c feature/add-description

# Verify current branch
git branch
```

**Talking Point:** "Branch names should describe what you're working on. feature/, bugfix/, hotfix/ are common prefixes."

### Step 4: Make Changes on Branch

```bash
# Edit the README
echo "" >> README.md
echo "This project demonstrates Git basics." >> README.md

# Stage and commit
git add README.md
git commit -m "Add project description to README"

# View the log
git log --oneline
```

### Step 5: Merge Back to Main

```bash
# Switch to main branch
git checkout main

# Merge the feature branch
git merge feature/add-description

# View the result
cat README.md
git log --oneline
```

**Talking Point:** "The main branch now has our changes. This is how features get integrated."

### Step 6: Push to Remote (GitHub)

```bash
# Add remote (replace with actual repo URL)
git remote add origin https://github.com/username/my-first-project.git

# Push to remote
git push -u origin main
```

**Talking Point:** "The -u flag sets up tracking so future pushes are simpler."

---

## Phase 3: Common Issues and Tips

**Time:** 5 minutes

### Issue: Forgot to Stage

```bash
git commit -m "Message"  # Nothing happens!
# Solution: git add first, then commit
```

### Issue: Wrong Commit Message

```bash
git commit --amend -m "Corrected message"
```

### Issue: Committed to Wrong Branch

```bash
# Move commit to correct branch (advanced)
git cherry-pick <commit-hash>
```

### Pro Tips

- Commit often, push regularly
- Write meaningful commit messages
- Pull before you push (when collaborating)

---

## Wrap-Up

**Recap Questions:**

1. What command initializes a Git repository?
2. What is the difference between `git add` and `git commit`?
3. Why do we use branches?

**Preview:**
> "Tomorrow we dive into Python. You'll use Git to track all your Python projects."

---

## Files Generated

- `diagrams/git-workflow.mermaid`
- `d002-demo-git-workflow.md` (this file)
