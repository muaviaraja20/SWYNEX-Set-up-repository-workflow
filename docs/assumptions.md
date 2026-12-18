# Project Assumptions

## Input Files
The project uses four files supplied with the internship assignment:

1. practice-data.csv
2. data-dictionary.csv
3. validation-template.csv
4. mock-input.json

## Data Information
- The practice dataset contains 24 records.
- The dataset contains five fields:
  run_id, stage, status, duration_seconds, version.
- run_id must be preserved as text.
- duration_seconds represents duration in seconds.
- The data is synthetic practice data.

## Assumptions
- Original input files will remain unchanged.
- Missing values will be detected and reported.
- Invalid values will be tested separately.
- No real personal information or credentials will be used.
- Validation rules will be documented before implementation.

## Limitations
This project uses local practice data only.
It does not connect to production systems.
