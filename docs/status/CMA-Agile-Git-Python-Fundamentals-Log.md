# CMA Week 1 Log: Agile, Git, Python Fundamentals

## Weekly Epic

**Data Foundations Journey Begins:** This week introduces trainees to the foundational pillars of modern software development. Starting with the Agile mindset and SDLC, they learn how professional teams plan and execute work. Git fundamentals establish version control discipline from day one. The remainder of the week immerses them in Python—from basic syntax through data types, control flow, functions, and finally object-oriented programming. By Friday, trainees will have a solid grasp of Python's core constructs and OOP principles.

## Naming Convention

| Type | Prefix | Example |
|------|--------|---------|
| Written Content | `c` | `c001-topic-name.md` |
| Instructor Demo | `d` | `d001-name.md` |
| Trainee Exercise | `e` | `e001-name.md` |

## Content Numbering Reference

| Day | Content Range | Count |
|-----|---------------|-------|
| Monday | c001-c013 | 13 |
| Tuesday | c014-c019 | 6 |
| Wednesday | c020-c032 | 13 |
| Thursday | c033-c039 | 7 |
| Friday | c040-c044 | 5 |
| **Total** | c001-c044 | **44** |

---

## 1-Monday

### Written Content

- [x] Create `c001-full-stack-overview.md`: Explain what full-stack development entails, front-end vs back-end, and career context.
- [x] Create `c002-interpreter-vs-compiler.md`: Compare interpreted and compiled languages, with Python as an example of interpreted.
- [x] Create `c003-repl-jupyter.md`: Introduce the Python REPL and Jupyter notebooks for interactive coding.
- [x] Create `c004-introduction-to-sdlc.md`: Describe the Software Development Life Cycle and its importance.
- [x] Create `c005-waterfall.md`: Explain the Waterfall methodology, its phases, pros and cons.
- [x] Create `c006-agile.md`: Introduce Agile philosophy, the Agile Manifesto, principles.
- [x] Create `c007-agile-vs-waterfall.md`: Compare and contrast Agile and Waterfall approaches.
- [x] Create `c008-story-pointing.md`: Explain story points, estimation techniques, and their role in sprint planning.
- [x] Create `c009-scrum-ceremonies.md`: Cover sprint planning, daily standups, sprint review, and retrospective.
- [x] Create `c010-source-control-management.md`: Define SCM, VCS, CVCS vs DVCS, and why version control matters.
- [x] Create `c011-initializing-a-repository.md`: Walk through `git init`, `.git` folder, and initial setup.
- [x] Create `c012-pushing-to-a-remote-repository.md`: Explain remotes, `git remote add`, and `git push`.
- [x] Create `c013-git-commit-branch-merge-push-pull.md`: Cover the Git workflow: staging, committing, branching, merging, pushing, and pulling.

### Instructor Demo

- [x] Create `d001-agile-board.md`: Demonstrate setting up a simple Kanban/Scrum board (e.g., Trello, Jira) and explaining ceremonies.
- [x] Create `d002-git-workflow.md`: Live demo of initializing a repo, making commits, creating branches, merging, and pushing to remote.

### Trainee Exercise

- [x] Create `e001-git-basics.md`: Trainees practice init, add, commit, branch, merge, push on a sample project.

---

## 2-Tuesday

### Written Content

- [x] Create `c014-what-is-python-why-python.md`: Cover Python's history, use cases, simplicity, and popularity.
- [x] Create `c015-python-syntax.md`: Explain indentation, colons, and Python's clean syntax style.
- [x] Create `c016-comments.md`: Describe single-line (`#`) and multi-line comments/docstrings.
- [x] Create `c017-variables-and-datatypes.md`: Introduce variables, dynamic typing, and Python's core data types.
- [x] Create `c018-operators.md`: Cover arithmetic, comparison, logical, assignment, and membership operators.
- [x] Create `c019-user-input-and-output.md`: Explain `input()`, `print()`, and string formatting.

### Instructor Demo

- [x] Create `d003-python-basics.md`: Live coding showing variable assignment, type checking, input/output operations.

### Trainee Exercise

- [x] Create `e002-python-intro.md`: Trainees write a script that takes user input, performs calculations, and prints formatted output.

---

## 3-Wednesday

### Written Content

- [x] Create `c020-namespaces.md`: Explain local, global, and built-in namespaces in Python.
- [x] Create `c021-strings.md`: Cover string creation, methods, slicing, and formatting (f-strings).
- [x] Create `c022-casting.md`: Describe type conversion functions (`int()`, `float()`, `str()`).
- [x] Create `c023-boolean.md`: Explain boolean type, truthy/falsy values, and boolean operations.
- [x] Create `c024-lists.md`: Cover list creation, indexing, slicing, methods (append, remove, etc.).
- [x] Create `c025-tuples.md`: Explain immutable sequences, tuple packing/unpacking.
- [x] Create `c026-range.md`: Describe the `range()` function and its use in loops.
- [x] Create `c027-sets.md`: Cover set creation, uniqueness, set operations (union, intersection).
- [x] Create `c028-binary-type.md`: Introduce bytes and bytearray types.
- [x] Create `c029-nontype.md`: Explain `None`, its purpose, and checking for None.
- [x] Create `c030-dictionaries.md`: Cover key-value pairs, dictionary methods, and iteration.
- [x] Create `c031-numbers.md`: Explain int, float, complex types and numeric operations.
- [x] Create `c032-datetime.md`: Introduce the datetime module, creating and formatting date/time objects.

### Instructor Demo

- [x] Create `d004-data-types.md`: Demonstrate creating and manipulating lists, tuples, sets, dicts, and datetime.

### Trainee Exercise

- [x] Create `e003-data-structures.md`: Trainees build a contact book using dictionaries and lists.

---

## 4-Thursday

### Written Content

- [x] Create `c033-if-else.md`: Explain conditional statements, elif chains, and nested conditions.
- [x] Create `c034-while.md`: Cover while loops, break, continue, and avoiding infinite loops.
- [x] Create `c035-for.md`: Explain for loops, iterating over sequences, enumerate, and zip.
- [x] Create `c036-function.md`: Introduce function definition, parameters, return values, and docstrings.
- [x] Create `c037-arrays.md`: Explain Python's array module and comparison with lists.
- [x] Create `c038-lambda.md`: Cover lambda expressions, use cases with map, filter, reduce.
- [x] Create `c039-comprehensions.md`: Introduce list, dict, and set comprehensions with practical examples.

### Instructor Demo

- [x] Create `d005-control-flow.md`: Show branching logic, loops, and function definitions with practical examples.

### Trainee Exercise

- [x] Create `e004-control-flow.md`: Collaborative quiz game project using pair programming (Thursday Protocol).

---

## 5-Friday

### Written Content

- [x] Create `c040-classes-and-objects.md`: Introduce classes, constructors (`__init__`), attributes, and methods. *(Rename from c039)*
- [x] Create `c041-oop-concepts.md`: Explain OOP pillars: encapsulation, abstraction, inheritance, polymorphism. *(Rename from c040)*
- [x] Create `c042-inheritance.md`: Cover single and multiple inheritance, `super()`, and method overriding. *(Rename from c041)*
- [x] Create `c043-iterators.md`: Explain the iterator protocol, `__iter__()`, `__next__()`, and custom iterators. *(Rename from c042)*
- [x] Create `c044-scope.md`: Describe LEGB rule (Local, Enclosing, Global, Built-in) and the `global` keyword. *(Rename from c043)*

### Instructor Demo

- [x] Create `d006-oop.md`: Demonstrate class creation, inheritance, and polymorphism with a practical example.

### Trainee Exercise

- [x] Create `e005-oop.md`: Trainees design a pet shelter class hierarchy with inheritance and polymorphism.

---

## Progress Summary

| Type | Total | Completed | Remaining |
|------|-------|-----------|-----------|
| Written Content | 44 | 44 | 0 |
| Instructor Demo | 6 | 6 | 0 |
| Trainee Exercise | 5 | 5 | 0 |
| **Total** | **55** | **55** | **0** |

## Pending Actions

1. **Create** `c039-comprehensions.md` (new content)
2. **Rename** existing Friday content files:
   - `c039-classes-and-objects.md` → `c040-classes-and-objects.md`
   - `c040-oop-concepts.md` → `c041-oop-concepts.md`
   - `c041-inheritance.md` → `c042-inheritance.md`
   - `c042-iterators.md` → `c043-iterators.md`
   - `c043-scope.md` → `c044-scope.md`

**Status:** Week 1 nearly complete. Comprehensions content and file renaming pending.
