import csv
import sys

required_fields = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version"
]

file_path = sys.argv[1] if len(sys.argv) > 1 else "working/practice-data-working.csv"

errors = []

print("Checking file:", file_path)

try:
    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != required_fields:
            errors.append("Incorrect or missing CSV columns")

        else:
            rows = list(reader)
            print("Total records:", len(rows))

            if not rows:
                errors.append("Input file is empty")

            for row_number, row in enumerate(rows, start=2):

                for field in required_fields:
                    if not row[field] or not row[field].strip():
                        errors.append(
                            f"Row {row_number}: Missing value in {field}"
                        )

                duration = row["duration_seconds"].strip()

                if duration:
                    try:
                        value = int(duration)

                        if value < 0:
                            errors.append(
                                f"Row {row_number}: Negative duration"
                            )

                    except ValueError:
                        errors.append(
                            f"Row {row_number}: Duration must be an integer"
                        )

except FileNotFoundError:
    errors.append("File not found")

if errors:
    print("\nVALIDATION FAILED")

    for error in errors:
        print("ERROR:", error)

    sys.exit(1)

else:
    print("\nVALIDATION PASSED")
