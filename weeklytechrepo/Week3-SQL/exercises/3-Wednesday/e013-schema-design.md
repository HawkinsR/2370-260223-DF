# Exercise: Schema Design and Normalization Lab

## Overview

In this exercise, you will normalize a denormalized dataset and implement it with proper keys and constraints. This is a **Hybrid** exercise combining design analysis with SQL implementation.

**Estimated Time:** 3 hours

---

## The Scenario

You've been given a legacy spreadsheet that a company has been using to track their training program. The data is messy and denormalized. Your job is to:

1. Analyze the problems with the current structure
2. Normalize it to 3NF
3. Implement the normalized schema in PostgreSQL

---

## Part 1: Analyze the Problem (30 minutes)

### The Legacy Data

This is what the current "database" looks like (a single table):

```
TRAINING_TRACKER
+----------+----------+-----------+---------------+----------------+-------------+------+----------------+
| train_id | emp_name | emp_email | emp_phone     | course_names   | course_hrs  | cert | instructor     |
+----------+----------+-----------+---------------+----------------+-------------+------+----------------+
| 1        | Alice    | a@co.com  | 555-1111      | SQL,Python     | 40,30       | Y,N  | Dr.Smith,Dr.Lee|
| 2        | Bob      | b@co.com  | 555-2222      | SQL            | 40          | Y    | Dr.Smith       |
| 3        | Alice    | a@co.com  | 555-1111      | Java           | 50          | N    | Dr.Lee         |
| 4        | Carol    | c@co.com  | 555-3333      | Python,Java    | 30,50       | Y,N  | Dr.Lee,Dr.Lee  |
+----------+----------+-----------+---------------+----------------+-------------+------+----------------+
```

### Task 1.1: Identify Problems

List at least 5 problems with this table structure:

1. _______________________________________________
2. _______________________________________________
3. _______________________________________________
4. _______________________________________________
5. _______________________________________________

### Task 1.2: Identify Entities

What distinct entities can you identify from this data?

| Entity | Potential Attributes |
|--------|---------------------|
| 1. | |
| 2. | |
| 3. | |
| 4. | |

---

## Part 2: Normalize the Data (45 minutes)

### Task 2.1: First Normal Form (1NF)

Convert the table to 1NF by eliminating multi-valued columns.

Draw or describe what the 1NF table(s) would look like:

```
Your 1NF structure here (can be text or diagram)
```

### Task 2.2: Second Normal Form (2NF)

Identify and remove partial dependencies:

| Original Table | New Table | Reason for Separation |
|----------------|-----------|----------------------|
| | | |

### Task 2.3: Third Normal Form (3NF)

Identify and remove transitive dependencies:

| Column | Depends on | Move to Table |
|--------|-----------|---------------|
| | | |

### Task 2.4: Final ERD

Create an ERD diagram showing your normalized structure with:

- All tables
- Primary and foreign keys
- Relationships with cardinality

---

## Part 3: Implement the Schema (60 minutes)

### Task 3.1: Create Tables

Write CREATE TABLE statements for all your normalized tables. Include:

```sql
-- Employee table
CREATE TABLE employees (
    -- Your columns here with appropriate constraints
);

-- Courses table
CREATE TABLE courses (
    -- Your columns here
);

-- Add more tables as needed...

-- Don't forget junction tables for M:N relationships!
```

### Task 3.2: Apply Constraints

Ensure your tables have:

- [ ] Primary keys
- [ ] Foreign keys with appropriate ON DELETE actions
- [ ] NOT NULL where appropriate
- [ ] UNIQUE constraints where needed
- [ ] CHECK constraints for data validation

### Task 3.3: Migrate the Data

Write INSERT statements to populate your normalized tables with the original data:

```sql
-- Insert employees
INSERT INTO employees (...) VALUES ...

-- Insert courses
INSERT INTO courses (...) VALUES ...

-- Insert enrollments/completions
INSERT INTO ... VALUES ...
```

---

## Part 4: Verify Your Design (30 minutes)

### Task 4.1: Query Tests

Write queries to verify your schema works correctly:

**Query A:** Show all courses Alice has taken with their instructors

```sql
-- Your query here
```

**Query B:** Count how many certifications each employee has earned

```sql
-- Your query here
```

**Query C:** Find all employees who have taken Python

```sql
-- Your query here
```

**Query D:** Show the total hours of training per employee

```sql
-- Your query here
```

### Task 4.2: Constraint Tests

Try these operations and note what happens:

1. Try to insert an enrollment for a non-existent employee:

```sql
-- What error do you get?
```

1. Try to delete a course that employees have taken:

```sql
-- What happens based on your CASCADE settings?
```

---

## Submission Checklist

- [ ] Problems identified (at least 5)
- [ ] Entities identified (at least 4)
- [ ] 1NF, 2NF, 3NF documented
- [ ] ERD diagram created
- [ ] All CREATE TABLE statements
- [ ] Data migrated successfully
- [ ] Query tests passing

---

## Evaluation Criteria

| Criterion | Points |
|-----------|--------|
| Problem Analysis | 15 |
| Correct Normalization | 25 |
| ERD Diagram | 15 |
| SQL Implementation | 25 |
| Constraint Usage | 10 |
| Query Verification | 10 |
| **Total** | **100** |

---

## Hints

<details>
<summary>Click for normalization hints</summary>

**1NF Hint:** You'll need to split the comma-separated values into separate rows first.

**2NF Hint:** Employee info (name, email, phone) doesn't depend on which course they took.

**3NF Hint:** Course hours and instructor might depend on the course, not on the enrollment.

**Junction Table Hint:** You'll likely need an "enrollments" or "training_completions" table to link employees and courses.

</details>
