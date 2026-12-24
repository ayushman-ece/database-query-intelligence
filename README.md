# 🗄️ Database Performance & Query Intelligence

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)
![Status](https://img.shields.io/badge/Project-Completed-success)

## Overview

Database Performance & Query Intelligence is a Python-based
database monitoring and SQL analysis application.

It provides an interactive interface to explore SQLite
database structures, execute read-only SQL queries,
measure query execution time and inspect query history.

## Problem Statement

Developers often need to inspect database structures
and understand how their SQL queries perform.

This project provides a centralized dashboard for
database exploration and query performance monitoring.

## Objectives

- Explore database tables and schemas.
- Execute read-only SQL queries.
- Measure query execution time.
- Inspect returned records.
- Maintain query execution history.
- Export query results and performance reports.

## Features

- SQLite database initialization.
- Database overview.
- Table and schema exploration.
- Read-only SQL query editor.
- Query execution timing.
- Query result visualization.
- Query history tracking.
- Performance charts.
- CSV exports.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| SQLite | Database |
| Streamlit | Dashboard |
| Pandas | Result processing |
| Plotly | Visualization |

## Methodology

### Query Execution Time

The application uses Python's `time.perf_counter()`
to measure elapsed query execution time.

### Database Exploration

SQLite metadata is used to retrieve table names,
column definitions and row counts.

### Query Safety

The SQL interface allows SELECT and WITH statements.
The SQLite authorizer blocks database modifications
and schema-changing operations.

## Project Structure

database-query-intelligence/
├── app.py
├── db_analyzer.py
├── requirements.txt
├── README.md
└── .gitignore

## Installation

Clone the repository:

    git clone https://github.com/ayushman-ece/database-query-intelligence.git

Navigate into the project:

    cd database-query-intelligence

Create a virtual environment:

    python -m venv .venv

Activate it:

    .venv\Scripts\activate

Install dependencies:

    pip install -r requirements.txt

Run the dashboard:

    streamlit run app.py

## Sample Database

The application creates a local SQLite database
with two demonstration tables:

- customers
- orders

The database is generated automatically when
the application starts.

## Limitations

- SQLite is the only supported database.
- Sample database records are synthetic.
- Query timing depends on system load.
- Query timing is not a full database benchmark.
- Only read-only SQL queries are supported.
- Database size refers to the local database file.

## Future Improvements

- MySQL and PostgreSQL support.
- Query execution plan analysis.
- Index recommendations.
- Slow-query detection.
- Database connection management.
- Historical performance storage.
- Query optimization suggestions.

## Author

Ayushman Tiwari

GitHub:
https://github.com/ayushman-ece