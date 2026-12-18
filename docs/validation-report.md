# Validation Report

## Project
Set up repository workflow

## Test Results

### T01 - Normal Input
- Expected: Valid input should be accepted.
- Observed: 24 records found. All required columns present. No missing values.
- Result: PASS
- Evidence: evidence/T01-normal.txt

### T02 - Missing or Empty Input
- Expected: Missing status should be detected.
- Observed: Row 2: Missing value in status.
- Result: PASS
- Evidence: evidence/T02-missing.txt
- Exit code: 1 (expected rejection)

### T03 - Constraint Violation
- Expected: Negative duration should be rejected.
- Observed: Row 2: Negative duration.
- Result: PASS
- Evidence: evidence/T03-constraint.txt
- Exit code: 1 (expected rejection)

## Summary

All three validation scenarios behaved as expected.

The validation script:
- Accepted valid input.
- Detected missing required values.
- Rejected negative duration values.

## Limitations
- Synthetic practice data only.
- Local testing and automated CI testing.
- Negative duration is treated as invalid.
- No production systems are connected.
