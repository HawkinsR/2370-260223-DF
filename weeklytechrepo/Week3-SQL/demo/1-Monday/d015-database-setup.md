# Demo: Database Setup and PostgreSQL Basics

## Overview

This demo covers installing PostgreSQL, creating a database, connecting with a SQL client, and running basic queries. This is a **Hybrid** demo combining conceptual understanding with hands-on implementation.

**Estimated Time:** 45 minutes

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 15 minutes

### Open the Diagram

Open `diagrams/database-architecture.mermaid` to visualize the database architecture.

### Discussion Points

1. **Client-Server Model:** Explain how applications connect to the database server.
2. **Database vs Schema vs Table:** Draw the hierarchy of database objects.
3. **SQL Client Role:** Show how psql/pgAdmin sits between you and the database.

```
┌─────────────────────────────────────────────────────────────┐
│                    PostgreSQL Server                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                   Database (company_db)              │    │
│  │  ┌─────────────────────────────────────────────┐    │    │
│  │  │              Schema (public)                 │    │    │
│  │  │  ┌─────────┐ ┌─────────┐ ┌─────────┐       │    │    │
│  │  │  │employees│ │products │ │ orders  │       │    │    │
│  │  │  └─────────┘ └─────────┘ └─────────┘       │    │    │
│  │  └─────────────────────────────────────────────┘    │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
         ▲                    ▲                    ▲
         │                    │                    │
    ┌────┴────┐          ┌────┴────┐          ┌────┴────┐
    │  psql   │          │ pgAdmin │          │  App    │
    └─────────┘          └─────────┘          └─────────┘
```

### Key Questions for the Class

- "What's the difference between a database and a table?"
- "Why do we use schemas to organize tables?"
- "How is connecting to PostgreSQL similar to connecting to a website?"

---

## Phase 2: The Code (Live Implementation)

**Time:** 30 minutes

### Step 1: Verify PostgreSQL Installation

Open a terminal and check PostgreSQL is running:

```bash
# Check PostgreSQL version
psql --version

# Check service status (Windows)
pg_isready

# Alternative: Check if PostgreSQL process exists
```

**Instructor Note:** If not installed, walk through the installation process from postgresql.org.

### Step 2: Connect to PostgreSQL

```bash
# Connect as the default postgres user
psql -U postgres

# You'll be prompted for the password you set during installation
```

### Step 3: Explore the Server

```sql
-- List all databases
\l

-- Show current connection info
\conninfo

-- List users/roles
\du
```

**Discussion:** Explain these are "meta-commands" specific to psql, not standard SQL.

### Step 4: Create a New Database

```sql
-- Create our training database
CREATE DATABASE training_db;

-- List databases again to see our new one
\l

-- Connect to the new database
\c training_db
```

### Step 5: Create Your First Table

```sql
-- Create a simple employees table
CREATE TABLE employees (
    employee_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE,
    hire_date DATE DEFAULT CURRENT_DATE,
    salary DECIMAL(10, 2)
);

-- View the table structure
\d employees

-- List all tables
\dt
```

**Instructor Note:** Pause to explain each column definition and constraint.

### Step 6: Insert Sample Data

```sql
-- Insert your first employee
INSERT INTO employees (first_name, last_name, email, salary)
VALUES ('Alice', 'Smith', 'alice@company.com', 75000.00);

-- Insert more employees
INSERT INTO employees (first_name, last_name, email, salary)
VALUES 
    ('Bob', 'Johnson', 'bob@company.com', 65000.00),
    ('Carol', 'Williams', 'carol@company.com', 80000.00),
    ('David', 'Brown', 'david@company.com', 70000.00);
```

### Step 7: Query the Data

```sql
-- Select all employees
SELECT * FROM employees;

-- Select specific columns
SELECT first_name, last_name, salary FROM employees;

-- Filter with WHERE
SELECT * FROM employees WHERE salary > 70000;

-- Order results
SELECT * FROM employees ORDER BY salary DESC;
```

### Step 8: Using pgAdmin (Optional Visual Tool)

1. Open pgAdmin from the Start menu
2. Connect to your local PostgreSQL server
3. Navigate to: Servers → PostgreSQL → Databases → training_db → Schemas → public → Tables
4. Right-click employees → View/Edit Data → All Rows

**Instructor Note:** Show how the same operations work in a graphical interface.

### Step 9: Clean Up (Optional)

```sql
-- Exit psql
\q

-- Or drop the database if you want to start fresh
-- (Connect to a different database first)
-- DROP DATABASE training_db;
```

---

## Wrap-Up Discussion

- **PostgreSQL:** Powerful, open-source, ACID-compliant database
- **psql:** Command-line client for direct database interaction
- **pgAdmin:** Visual tool for database management
- **SQL:** The language we use to communicate with the database

## Common Issues to Address

1. Forgetting the semicolon at the end of SQL statements
2. Connection errors: Check PostgreSQL service is running
3. Permission denied: May need to run as postgres user
4. Database already exists: Use DROP DATABASE or choose a different name

## Code Files Reference

See `code/01-setup.sql` for the complete SQL script from this demo.




## Executing SQL Scripts

There are three main ways to execute a `.sql` script in PostgreSQL, depending on whether you are already logged into the `psql` shell or running it directly from your terminal.

### 1. From the Terminal (The "One-Liner")

If you haven't entered the PostgreSQL prompt yet, you can use the `-f` (file) flag. This is usually the fastest way to get the job done.

```bash
psql -U username -d database_name -f /path/to/your/file.sql
```

- **`-U`**: Your PostgreSQL username (e.g., `postgres`).
- **`-d`**: The name of the database you want to target.
- **`-f`**: The path to your `.sql` script.

### 2. From Inside the `psql` Shell

If you are already connected to your database and want to execute a script, use the `\i` (include) command:

```sql
database_name=# \i /path/to/your/file.sql
```

**Pro Tip:** If your file path has spaces in it, make sure to wrap the path in single quotes, like `\i 'C:/Users/My Name/script.sql'`.

### 3. Using Redirection (The Classic Way)

On Linux or macOS, you can also "pipe" the file into the command. This is functionally similar to the first method:

```bash
psql -U username -d database_name < /path/to/your/file.sql
```

#### Things to Keep in Mind

- **Permissions:** Ensure the user you are logging in as has the `CREATE` or `INSERT` permissions required by the commands in your file.
- **Error Handling:** If you want the script to stop immediately if it hits an error (rather than trying to push through), add `--set ON_ERROR_STOP=on` to your command.
- **Pathing:** If you are using the `\i` command inside the shell, it looks for the file relative to where you launched the terminal.

## Connecting from VS Code

Finding your connection string usually depends on where your database is hosted (locally or via a cloud provider), but the format follows a standard pattern.

In VS Code, most people use the **PostgreSQL** extension (by Chris Kolkman or Microsoft) to manage their data. When you set up a new connection, the extension will often ask for the components of the string individually, or you can paste the full URI.

### The Standard Connection URI Format

A PostgreSQL connection string follows this structure:

```text
postgresql://[user[:password]@][host][:port][/dbname]
```

Here is how you can find each piece:

- **User:** Usually `postgres` by default.
- **Password:** Whatever you set during installation.
- **Host:** Use `localhost` or `127.0.0.1` if it’s on your machine.
- **Port:** The default is `5432`.
- **Database Name:** The specific database you created (e.g., `my_app_db`).

### How to Find Details via CLI

If you aren't sure what your current settings are, run this command in your terminal while logged into `psql`:

```sql
SELECT current_user, current_database(), inet_server_addr(), inet_server_port();
```

This will output a table showing your user, DB name, IP address, and port.

### Connecting in VS Code

1. **Install an Extension:** Search the Marketplace for "PostgreSQL".
2. **Open the Database Tab:** Click the elephant or database icon in the sidebar.
3. **Add Connection:** Click the `+` icon.
4. **Enter the URI:** Paste your string or follow the prompts for host, user, and password.

#### A Quick Tip on "Trust"

If you are on a local machine and having trouble with passwords, check your `pg_hba.conf` file. Sometimes it's set to `trust` (no password needed) or `md5/scram-sha-256` (password required). If you're just starting out locally, `localhost` usually defaults to requiring the password you created at setup.




## Python, Pandas, and SQLAlchemy

To get this running, you’ll essentially be creating a "bridge" (the Engine) that allows Pandas to speak the same language as your PostgreSQL database.

### 1. The Ingredients (Dependencies)

You’ll need to install the core toolkit. We use `psycopg2` (or `psycopg2-binary`) as the actual driver that connects Python to Postgres, and `python-dotenv` to securely manage our database credentials without hardcoding them in the script.

```bash
pip install pandas sqlalchemy psycopg2-binary python-dotenv
```

### 2. Securing Your Credentials with `.env`

It's a security risk to hardcode your database password directly in your code (especially if you push to GitHub!). Instead, use a `.env` file to store your secrets.

1. **Create a file named `.env`** in the root of your project directory.
2. **Add your connection string** (or individual components) to the file:

    ```env
    # .env
    DATABASE_URL="postgresql://postgres:password@localhost:5432/my_training_db"
    ```

3. **IMPORTANT**: Make sure to add `.env` to your `.gitignore` file so it doesn't get committed to your repository!

### 3. Step-by-Step Implementation

Here is the standard workflow to extract data, do a quick transformation, and load it back safely.

#### A. Create the Engine

The "Engine" is a factory that manages your database connections. You only need to define this once, and we will use `python-dotenv` to securely load the connection string we just created.

```python
import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

# Securely fetch the connection string
conn_url = os.getenv("DATABASE_URL")

# Create the bridge to the database
engine = create_engine(conn_url)
```

#### B. Extract (Read from Postgres)

Pandas makes this very simple with `read_sql`. You can pass a table name or a full SQL query.

```python
# Pulling a specific query into a DataFrame
query = "SELECT * FROM trainees WHERE status = 'active'"
df = pd.read_sql(query, engine)

print(df.head())
```

#### C. Load (Write to Postgres)

This is where the magic happens. The `to_sql` method handles the `INSERT` statements for you.

```python
# Sending data back to a new or existing table
df.to_sql(
    name='processed_data', 
    con=engine, 
    if_exists='replace',  # Options: 'fail', 'replace', or 'append'
    index=False           # Usually best to keep this False unless you want the index as a column
)
```

##### Specifying Data Types and Foreign Keys

When you use `if_exists='replace'` or `if_exists='fail'`, Pandas tries to infer the data types for the new table, which might not be what you want (e.g. text might become a generic `TEXT` instead of `VARCHAR(50)`). Additionally, **Pandas cannot automatically create Foreign Keys or Primary Keys** when it creates a new table.

To maintain perfect relationships and precise column types, the best approach is to:

1. **Create your table schema in SQL first** (with all your perfect `REFERENCES` and `PRIMARY KEY` constraints).
2. **Use `if_exists='append'`** in Pandas to simply insert the rows into your structurally perfect table.

If you *do* want Pandas to create the table, but with specific PostgreSQL types, you can pass a dictionary of SQLAlchemy types to the `dtype` parameter:

```python
from sqlalchemy.types import Integer, String, DateTime, JSON

# Example: Enforcing specific PostgreSQL types when creating the table
df.to_sql(
    name='trainee_profiles',
    con=engine,
    if_exists='replace',
    index=False,
    dtype={
        'trainee_id': Integer(),
        'first_name': String(50),      # VARCHAR(50)
        'last_name': String(50),
        'enrollment_date': DateTime(), # TIMESTAMP
        'settings': JSON()             # JSON type
    }
)
```

*Note: Even when defining `dtype`, Pandas still won't create foreign key constraints for you. Creating the table in pure SQL beforehand is highly recommended for relational integrity.*

### 4. Common "Old-School" Gotchas

| Feature | Tip |
| :--- | :--- |
| **Performance** | If you are uploading +100k rows, add `method='multi'` to `to_sql`. It bundles inserts together instead of doing them one-by-one. |
| **Schema Types** | By default, `to_sql` might pick generic data types. If you need specific Postgres types (like JSONB or UUID), you have to define them in the `dtype` parameter. |
| **Connection Closing** | While SQLAlchemy manages a connection pool, it’s good practice to use a context manager: `with engine.connect() as conn:` when executing individual statements. |

## 5. SQLAlchemy ORM: Full Control Over Structure & Relationships

While Pandas is fantastic for analyzing and moving bulk data, **SQLAlchemy's Object Relational Mapper (ORM)** is the industry standard when you need strict control over your database schema, data validation, and foreign key relationships directly from Python.

Instead of writing raw SQL `CREATE TABLE` statements, you define your tables as Python classes.

### A. Defining the Base and Models

First, you set up a "Base" class that all your models will inherit from. Then, you define your tables as classes, and your columns as attributes. This uses the Modern (SQLAlchemy 2.0) syntax with `Mapped` and `mapped_column`.

```python
from sqlalchemy import create_engine, ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

# 1. Create the engine (your connection to the database)
engine = create_engine("postgresql://postgres:password@localhost:5432/my_training_db")

# 2. Define the Base class
class Base(DeclarativeBase):
    pass

# 3. Define your Tables (Models)
class Cohort(Base):
    __tablename__ = "cohorts"
    
    # Primary Key
    id: Mapped[int] = mapped_column(primary_key=True)
    # Explicit VARCHAR(50)
    name: Mapped[str] = mapped_column(String(50), nullable=False) 
    
    # Relationship: A cohort has many trainees
    trainees: Mapped[list["Trainee"]] = relationship(back_populates="cohort")

class Trainee(Base):
    __tablename__ = "trainees"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50))
    last_name: Mapped[str] = mapped_column(String(50))
    
    # Foreign Key: Links this trainee to an explicitly defined cohort
    cohort_id: Mapped[int] = mapped_column(ForeignKey("cohorts.id"))
    
    # Relationship: A trainee belongs to one cohort
    cohort: Mapped["Cohort"] = relationship(back_populates="trainees")
```

### B. Creating the Tables

Once your models are defined, SQLAlchemy can look at them and generate the perfectly structured `CREATE TABLE` SQL commands for you, including all the correct data types, primary keys, and foreign key constraints!

```python
# Create all tables in the database (that don't already exist)
Base.metadata.create_all(engine)
```

**Why use the ORM?**

- **Safety:** It protects you from SQL injection by parameterizing your queries.
- **Precision:** As seen above, you can specify exact string lengths (`String(50)`), nullable constraints (`nullable=False`), and primary keys (`primary_key=True`).
- **Developer Experience:** Your IDE (like VS Code) will give you great autocomplete when you query the database and retrieve records in Python! Instead of joining tables with raw SQL, you can just do `my_trainee.cohort.name`.