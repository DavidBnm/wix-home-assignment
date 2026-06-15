# Wix - Data Engineer Home Assignment

Enterprise-grade, optimized production pipeline submission.

## Architecture

This pipeline reads raw data, cleans customer email information (normalizing spacing and casing), and loads it into a relational SQLite database structure.

### Key Enhancements Added

1. **Robust Production Logging**: Replaced print statements with structured logger outputs.
2. **Proper Connection Handling**: Implemented context managers to avoid resource leaks.
3. **Optimized DB Access**: Refactored SQL queries to use `INNER JOIN` rather than `IN` subqueries for efficient execution planning.
4. **Type Safety & Modularity**: Added clear PEP 8 standard docstrings and type hints.

## Setup Instructions

1. Ensure Python 3.8+ is installed.
2. Install dependencies:
   ```bash
   pip install pandas
   ```
3. Run the pipeline:
   ```bash
   python test_pipeline.py
   ```
