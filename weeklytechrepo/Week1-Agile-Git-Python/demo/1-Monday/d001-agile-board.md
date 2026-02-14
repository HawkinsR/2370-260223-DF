# d001: Demo - Agile Board Setup

## Overview

**Topic:** Agile/Scrum Board Setup and Ceremonies  
**Type:** Conceptual (Component A)  
**Time:** 25-30 minutes  
**Prerequisites:** Written content c006-agile.md, c008-story-pointing.md, c009-scrum-ceremonies.md

## Learning Objectives

By the end of this demo, trainees will be able to:

- Set up a basic Kanban/Scrum board
- Understand the purpose of each column (To Do, In Progress, Done)
- Recognize how user stories flow through the board during a sprint

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 10 minutes

### Setup

1. Open `diagrams/scrum-board-flow.mermaid` or draw on whiteboard.
2. Explain the structure of a Scrum board.

### Talking Points

**The Board Structure:**

- "A Scrum board visualizes work. It's the team's single source of truth for sprint progress."
- "Columns represent workflow stages. The simplest board has three: To Do, In Progress, Done."

**User Stories:**

- "Each card is a user story - a small, valuable piece of work."
- "Stories move left to right as work progresses."

### Discussion Prompt
>
> "Why do you think we limit how many items can be 'In Progress' at once?"

Expected insight: Work-in-progress limits prevent multitasking chaos and help identify bottlenecks.

---

## Phase 2: Live Demo (Trello/Jira)

**Time:** 15 minutes

### Option A: Trello (Free, Simple)

1. **Create a new board:**
   - Navigate to trello.com
   - Create board: "Week 1 Sprint"

2. **Add columns (lists):**
   - "Backlog" (optional, for future work)
   - "To Do" (sprint commitment)
   - "In Progress"
   - "Review" (optional quality gate)
   - "Done"

3. **Create sample user stories:**

   ```
   Card 1: "As a user, I can log in with my email"
   Card 2: "As a user, I can reset my password"
   Card 3: "As a user, I can view my profile"
   ```

4. **Demonstrate story movement:**
   - Assign yourself to Card 1
   - Drag Card 1 to "In Progress"
   - "I'm now working on login. The board shows this at a glance."

5. **Add story points:**
   - Use labels or a Power-Up to show estimates
   - "This login story is a 3-pointer. Password reset is a 2."

### Option B: Jira (Enterprise)

1. Create a new Scrum project
2. Add stories to the backlog
3. Create a sprint and add stories
4. Start the sprint
5. Demonstrate the board view

---

## Phase 3: Connecting to Ceremonies

**Time:** 5 minutes

Walk through how the board is used in each ceremony:

| Ceremony | Board Usage |
|----------|-------------|
| **Sprint Planning** | Move stories from Backlog to To Do |
| **Daily Standup** | Review In Progress items, discuss blockers |
| **Sprint Review** | Showcase Done items to stakeholders |
| **Retrospective** | Analyze velocity, discuss process improvements |

### Key Takeaway
>
> "The board is not just a tool - it's the team's shared understanding of what's happening right now."

---

## Wrap-Up

**Recap Questions:**

1. What are the three basic columns on a Scrum board?
2. Why do stories move left to right?
3. How does the board help during daily standups?

**Preview:**
> "Now that you understand how teams organize work, let's look at how we track the code itself - with Git."

---

## Files Generated

- `diagrams/scrum-board-flow.mermaid`
- `d001-demo-agile-board.md` (this file)
