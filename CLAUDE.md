# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Structure

```
Claude Demo/
├── python/   # Python scripts and analysis
└── sql/      # SQL queries and schema definitions
```

## Python

### Setup

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Run a script

```bash
python main.py
```

### Run tests

```bash
pytest
```

## SQL

SQL files are organized by purpose:
- `schema/` — table definitions and DDL
- `queries/` — analytical and reporting queries

## Notes

- Python targets 3.11+
- SQL is written for Snowflake dialect
