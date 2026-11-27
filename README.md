# nl-to-sql-analyst
# 📊 Natural Language to SQL & Data Analyst Assistant

🔗 **Live Demo:** https://nl-to-sql-analyst-gxtwbsbqegnhxvsc9c6ypq.streamlit.app/ 
📖 **Visual Walkthrough:** [View DEMO.md](DEMO.md)

## Overview
An intelligent **Text-to-SQL and Data Analysis assistant** built with **Google Gemini**, **SQLAlchemy**, **Pandas**, and **FastAPI**. Users ask business questions in plain English, and the system inspects the live relational database schema, generates safe read-only SQL queries, self-corrects on any syntax errors, executes the query, and returns executive insights alongside an interactive data table and chart.

## Architecture
```mermaid
graph LR
    A[Natural Language Question] --> B[Schema-Aware SQL Generator]
    B --> C{Read-Only Security Guardrail}
    C -->|Blocked| D[Error Message]
    C -->|Safe SELECT| E[(SQLAlchemy / SQLite / Postgres)]
    E -->|SQL Error| B
    E -->|DataFrame| F[Pandas Analysis + Auto Chart]
    F --> G[Gemini Executive Summary]
```

## Key Features
* **Schema-Aware SQL Generation:** Dynamically inspects table definitions and foreign keys before generating SQL.
* **Self-Correcting Error Recovery:** Automatically feeds database error messages back to the LLM to repair and retry queries.
* **Read-Only Security Guardrail:** Blocks destructive commands (`DROP`, `DELETE`, `UPDATE`, `INSERT`, `ALTER`) before execution.
* **Automated Data Visualization:** Uses Pandas and Streamlit to render query results and bar charts automatically.
* **Full-Stack & Containerized:** FastAPI REST backend, Streamlit UI, and Docker Compose orchestration.

## Quick Start (Docker)
1. Clone the repository and create your environment file:
   ```bash
   cp .env.example .env
   ```
2. Add your `GOOGLE_API_KEY` inside `.env`.
3. Run with Docker Compose:
   ```bash
   docker-compose up --build
   ```
4. Open `http://localhost:8501` for the UI and `http://localhost:8000/docs` for Swagger API docs.
