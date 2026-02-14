# e001: Exercise - Git Basics

## Overview

| Attribute | Value |
|-----------|-------|
| **Mode** | Implementation (Code Lab) |
| **Duration** | 2-3 hours |
| **Prerequisites** | c010-c013 (SCM, Git workflow), d002 (Git demo) |
| **Deliverable** | A Git repository with commit history, branches, and remote |

---

## Learning Objectives

By completing this exercise, you will:

- Initialize and configure a Git repository
- Practice the add-commit-push workflow
- Create and merge branches
- Resolve a simple merge conflict
- Push to a remote repository (GitHub)

---

## The Scenario

You are starting a new project called "My Learning Journal." This will be a simple text-based journal where you document what you're learning each day. You'll use Git to track all your changes.

---

## Setup

### Prerequisites

- Git installed on your machine
- A GitHub account
- Terminal/Command Prompt access

### Getting Started

1. Create a new folder for your project
2. Open your terminal in that folder

---

## Core Tasks

### Task 1: Initialize Your Repository (15 min)

1. Create a new directory called `learning-journal`
2. Initialize a Git repository:

   ```bash
   git init
   ```

3. Configure your identity (if not already done):

   ```bash
   git config user.name "Your Name"
   git config user.email "your.email@example.com"
   ```

4. Create a `README.md` file with the following content:

   ```markdown
   # My Learning Journal
   
   A daily log of my software development learning journey.
   
   ## Structure
   - Each day has its own markdown file
   - Files are named: YYYY-MM-DD.md
   ```

5. Stage and commit:

   ```bash
   git add README.md
   git commit -m "Initial commit: Add README"
   ```

**Checkpoint:** Run `git log --oneline`. You should see one commit.

---

### Task 2: Build Your History (30 min)

Create three journal entries with separate commits:

1. **Entry 1 - Day 1:**
   - Create file: `entries/day-01.md`
   - Content: Write 2-3 sentences about what you learned about SDLC
   - Commit message: `"Add day 1 journal entry: SDLC overview"`

2. **Entry 2 - Day 2:**
   - Create file: `entries/day-02.md`
   - Content: Write 2-3 sentences about Agile methodology
   - Commit message: `"Add day 2 journal entry: Agile methodology"`

3. **Entry 3 - Day 3:**
   - Create file: `entries/day-03.md`
   - Content: Write 2-3 sentences about Git basics
   - Commit message: `"Add day 3 journal entry: Git fundamentals"`

**Checkpoint:** Run `git log --oneline`. You should see 4 commits total.

---

### Task 3: Branching and Merging (45 min)

1. **Create a feature branch:**

   ```bash
   git checkout -b feature/add-goals
   ```

2. **On the feature branch:**
   - Create file: `GOALS.md`
   - Content:

     ```markdown
     # Learning Goals
     
     ## Week 1
     - [ ] Understand SDLC phases
     - [ ] Practice Git workflow
     - [ ] Write first Python program
     
     ## Week 2
     - [ ] Master Python data types
     - [ ] Build a small project
     ```

   - Commit: `"Add learning goals document"`

3. **Switch back to main and make a change:**

   ```bash
   git checkout main
   ```

   - Update `README.md`: Add a new section `## Goals` with text: "See GOALS.md for learning objectives."
   - Commit: `"Update README with goals reference"`

4. **Merge the feature branch:**

   ```bash
   git merge feature/add-goals
   ```

5. **Delete the merged branch:**

   ```bash
   git branch -d feature/add-goals
   ```

**Checkpoint:** Run `git log --oneline --graph`. You should see the branch and merge.

---

### Task 4: Push to Remote (30 min)

1. **Create a new repository on GitHub:**
   - Name: `learning-journal`
   - Do NOT initialize with README (you already have one)

2. **Link your local repo to GitHub:**

   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/learning-journal.git
   ```

3. **Push your work:**

   ```bash
   git push -u origin main
   ```

4. **Verify:** Visit your GitHub repository and confirm all files are there.

---

### Stretch Goal: Handle a Conflict (Optional, 30 min)

1. Create a new branch: `feature/update-readme`
2. On the branch, edit `README.md` line 3 to say: "A **daily** log of my journey."
3. Switch to `main` and edit the same line to say: "A **weekly** log of my journey."
4. Commit both changes
5. Try to merge - you'll get a conflict!
6. Resolve the conflict by choosing one version (or combining them)
7. Complete the merge

---

## Definition of Done

- [ ] Repository initialized with at least 5 commits
- [ ] At least 3 journal entries in `entries/` folder
- [ ] Evidence of branch creation and merge in git log
- [ ] Repository pushed to GitHub
- [ ] (Stretch) Merge conflict resolved

---

## Submission

Provide your instructor with:

1. The URL to your GitHub repository
2. A screenshot of `git log --oneline --graph` showing your commit history

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "fatal: not a git repository" | Run `git init` first |
| Push rejected | Try `git pull origin main` first |
| Merge conflict | Edit the conflicting file, remove markers, then `git add` and `git commit` |
