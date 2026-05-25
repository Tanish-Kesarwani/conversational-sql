# Conversational SQL Agent with Natural Language BI

An LLM-powered conversational SQL assistant that enables users to query relational databases using plain English. The system converts natural language into SQL, validates generated queries, executes them against a database, retries failed queries intelligently, and returns structured results.

---

## Project Overview

The objective of this project is to allow non-technical users to interact with databases without writing SQL manually.

Example:

### User Query

```text
Show top 5 products by list price
```

### Generated SQL

```sql
SELECT ProductID, Name, ListPrice
FROM Product
ORDER BY ListPrice DESC
LIMIT 5;
```

### Output

```json
[
  {
    "ProductID":749,
    "Name":"Road-150 Red, 62",
    "ListPrice":3578.27
  }
]
```

---

## System Architecture

```text
                         User Query
                              ↓
                     SQL Workflow Service
                              ↓
          ┌─────────────────────────────────┐
          │                                 │
          │        SQL Agent                │
          │                                 │
          │  Natural Language → SQL         │
          │                                 │
          └─────────────────────────────────┘
                              ↓
          ┌─────────────────────────────────┐
          │                                 │
          │      Validation Agent           │
          │                                 │
          │   SQL Syntax Validation         │
          │                                 │
          └─────────────────────────────────┘
                              ↓
          ┌─────────────────────────────────┐
          │                                 │
          │       Query Executor            │
          │                                 │
          │      Execute SQL Query          │
          │                                 │
          └─────────────────────────────────┘
                              ↓
          ┌─────────────────────────────────┐
          │                                 │
          │         Retry Agent             │
          │                                 │
          │ Retry on SQL Generation Failure │
          │                                 │
          └─────────────────────────────────┘
                              ↓
                          Results
```

---

## Current Features

### Database Integration

- SQLAlchemy-based database connection
- Session management
- AdventureWorksLT integration

---

### Natural Language → SQL Generation

Features:

- Converts natural language to SQL
- Dynamically injects schema context
- Supports Groq/OpenAI providers
- Cleans LLM-generated SQL automatically

---

### SQL Validation

Features:

- SQL syntax validation using sqlparse
- Restricts unsafe SQL execution
- Allows only SELECT queries

---

### Query Execution

Features:

- Executes SQL queries
- Converts query output into JSON format
- Structured response handling

---

### Retry Mechanism

Implemented retry strategies:

#### Strategy 1

Formatting fixes

Example:

```sql
SELECT *
FROM Product;
```

↓

```sql
SELECT *
FROM Product
```

#### Strategy 2

Regenerate SQL using original query

#### Strategy 3

Generate simplified SQL query

---

### SQL Workflow

Implemented complete query execution workflow:

```text
Generate SQL
      ↓
Validate SQL
      ↓
Execute Query
      ↓
Retry if Failed
      ↓
Return Results
```

---

## Technology Stack

### Backend

- FastAPI
- SQLAlchemy
- LangChain
- Groq API
- OpenAI API
- Python
- sqlparse

### Database

- AdventureWorksLT Database
- SQLite

### Testing

- Pytest

---

## Folder Structure

```text
Conversational-SQL-Engine/

│
├── AdventureWorksLT.db
│
└── backend/
    │
    ├── agents/
    │   │
    │   ├── sql_agent/
    │   │      ├── __init__.py
    │   │      └── agent.py
    │   │
    │   ├── validation_agent/
    │   │      ├── __init__.py
    │   │      └── agent.py
    │   │
    │   └── retry_agent/
    │          ├── __init__.py
    │          └── agent.py
    │
    ├── config/
    │      └── settings.py
    │
    ├── db/
    │      └── connection.py
    │
    ├── services/
    │      ├── llm_service.py
    │      ├── schema_service.py
    │      ├── query_executor.py
    │      └── sql_workflow.py
    │
    ├── tests/
    │      ├── test_db.py
    │      ├── test_schema.py
    │      ├── test_llm.py
    │      ├── test_sql_agent.py
    │      ├── test_validation.py
    │      ├── test_executor.py
    │      └── test_workflow.py
    │
    ├── .env
    ├── requirements.txt
    └── main.py
```

---

## Installation Guide

### Clone Repository

```bash
git clone <repository_url>

cd Conversational-SQL-Engine
```

---

### Create Virtual Environment

Windows:

```bash
python -m venv venv

venv\Scripts\activate
```

Linux/Mac:

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Configuration

Create:

```text
backend/.env
```

Add:

```env
DATABASE_URL=sqlite:///../AdventureWorksLT.db

GROQ_API_KEY=your_groq_api_key

OPENAI_API_KEY=

LLM_PROVIDER=groq

MODEL_NAME=llama-3.3-70b-versatile
```

---

## Running Tests

### Database Test

```bash
python -m tests.test_db
```

### Schema Test

```bash
python -m tests.test_schema
```

### LLM Test

```bash
python -m tests.test_llm
```

### SQL Generation Test

```bash
python -m tests.test_sql_agent
```

### Validation Test

```bash
python -m tests.test_validation
```

### Query Execution Test

```bash
python -m tests.test_executor
```

### Full Workflow Test

```bash
python -m tests.test_workflow
```

---

## Sample Queries

```text
Show top 5 products by list price

Find products with price greater than 1000

List all customers

Find highest priced products

Show customer details

Find products ordered by price
```

---

## Progress

### Phase 2 Status

- [x] Database Integration
- [x] Natural Language → SQL Pipeline
- [x] SQL Validation
- [x] Retry Mechanism
- [x] Error Handling Workflow

---

## Upcoming Work

### Phase 3

- FastAPI endpoints
- SQL explanation module
- Accuracy metrics
- Spider benchmark evaluation

### Phase 4

- Query optimizer sub-agent
- Integration tests
- Real-time collaboration
- Deployment

---

## Team Responsibilities

| Team Member | Responsibility |
|-------------|---------------|
| Amaan | Supervisor Agent + Conversation Layer |
| Tanish | SQL Engine + Validation + Retry |
| Tamil | Frontend + Evaluation |

---

## Author

Tanish Kesarwani