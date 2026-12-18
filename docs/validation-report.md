# Validation Report

## Project
Set up repository workflow

## Test Results

### T01 - Normal Input
- Expected: Valid input should be accepted.
- Observed: 24 records found. All required columns present. No missing values.
- Result: PASS
- Evidence: Normal validation command output.

### T02 - Missing or Empty Input
- Expected: Missing status should be detected.
- Observed: Row 2: Missing value in status.
- Result: PASS
- Evidence: tests/missing-input.csv

### T03 - Constraint Violation
- Expected: Negative duration should be rejected.
- Observed: Row 2: Negative duration.
- Result: PASS
- Evidence: tests/constraint-violation.csv

## Summary
All three validation scenarios behaved as expected.

The validation script successfully accepted normal input
and detected missing and invalid values.

## Limitations
- Synthetic practice data only.
- Local testing only.
- Negative duration is treated as invalid.
