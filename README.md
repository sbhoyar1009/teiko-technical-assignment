# Immune Cell Count Analysis

## Overview

This project analyzes immune cell count data from a clinical trial to understand how the drug candidate miraclib affects immune cell populations. It includes data loading, statistical analysis, and an interactive dashboard.

## Database Schema

The relational database uses SQLite with a single table `samples` that stores all the data from `cell-count.csv`.

### Table: samples

- `project` (TEXT): Project identifier
- `subject` (TEXT): Subject identifier
- `condition` (TEXT): Condition (e.g., melanoma, carcinoma)
- `age` (INTEGER): Age of subject
- `sex` (TEXT): Sex (M/F)
- `treatment` (TEXT): Treatment (miraclib, phauximab)
- `response` (TEXT): Response (yes/no)
- `sample` (TEXT, PRIMARY KEY): Sample identifier
- `sample_type` (TEXT): Sample type (PBMC)
- `time_from_treatment_start` (INTEGER): Time from treatment start
- `b_cell` (INTEGER): B cell count
- `cd8_t_cell` (INTEGER): CD8 T cell count
- `cd4_t_cell` (INTEGER): CD4 T cell count
- `nk_cell` (INTEGER): NK cell count
- `monocyte` (INTEGER): Monocyte count

### Design Rationale

A single denormalized table was chosen for simplicity and direct mapping to the CSV structure. This allows for easy querying and analysis. The `sample` column serves as the primary key since each row represents a unique sample.

### Scalability

For hundreds of projects and thousands of samples:
- Add indexes on frequently queried columns (e.g., `condition`, `treatment`, `response`, `time_from_treatment_start`)
- Partition the table by project if needed
- For various analytics, create views or materialized views for common aggregations
- If additional metadata or relationships are added, consider normalizing (e.g., separate tables for subjects, projects)

## Code Structure

- `load_data.py`: Initializes the SQLite database and loads data from `cell-count.csv`
- `analysis.py`: Performs data analysis for Parts 2-4, generating output files
- `dashboard.py`: Streamlit application for interactive visualization
- `requirements.txt`: Python dependencies
- `Makefile`: Build automation

The code is structured modularly with separate scripts for each phase, allowing for easy maintenance and sequential execution.

## Instructions

### Prerequisites
- Python 3.8+
- Git

### Running Locally

1. Clone the repository
2. Run `make setup` to install dependencies
3. Run `make pipeline` to execute the data pipeline
4. Run `make dashboard` to start the interactive dashboard

### GitHub Codespaces

The repository is configured for GitHub Codespaces. After opening in Codespaces:

1. Run `make setup`
2. Run `make pipeline`
3. Run `make dashboard`

The dashboard will be available at the provided Codespaces URL.

## Dashboard

The interactive dashboard displays:
- Part 2: Summary table of cell frequencies
- Part 3: Statistical analysis with boxplots and significance tests
- Part 4: Subset analysis results

Access the dashboard at http://localhost:8501 (or the Codespaces URL) after running `make dashboard`.