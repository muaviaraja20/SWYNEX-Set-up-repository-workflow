# Set Up Repository Workflow

## Project Overview

This project demonstrates a basic DevOps repository workflow using Git,
GitHub Actions, feature branches, and automated CSV data validation.

The project uses synthetic practice data supplied for the internship assignment.

## Project Structure

- inputs/original/ - Original assignment files
- working/ - Working copy of practice data
- tests/ - Test datasets for validation scenarios
- docs/ - Project assumptions, reports, and workflow diagram
- evidence/ - Validation evidence
- .github/workflows/ - GitHub Actions CI workflow
- validate.py - CSV validation script

## Requirements

- Git
- Python 3.12 or later

## Setup

Clone the repository:

    git clone YOUR_REPOSITORY_URL

Open the project directory:

    cd SWYNEX-Set-up-repository-workflow

## Run Validation

Normal input:

    python3 validate.py working/practice-data-working.csv

Missing input test:

    python3 validate.py tests/missing-input.csv

Constraint violation test:

    python3 validate.py tests/constraint-violation.csv

## Validation Scenarios

1. Normal input: Accepts valid CSV data.
2. Missing input: Detects missing required values.
3. Constraint violation: Rejects negative duration values.

## Git Branching Workflow

- main: Main project branch.
- feature/ci-workflow: Feature development branch.
- Pull Requests: Changes are proposed for main.
- GitHub Actions: Runs automated validation checks.

See docs/workflow-diagram.md for the workflow diagram.

## Continuous Integration

GitHub Actions runs validation checks when changes are pushed
to main or feature branches and when Pull Requests target main.

## Assumptions and Limitations

- Data is synthetic and intended for practice only.
- Original input files remain unchanged.
- Duration is measured in seconds.
- Negative duration values are invalid.
- Testing is performed locally and through GitHub Actions.
- No production systems or real credentials are used.

## Validation Report

See docs/validation-report.md for test results.

## License and Data

This is an educational internship practice project.
