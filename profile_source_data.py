"""
Retail ETL - Task 01: Profile Source Data
Run: python profile_source_data.py
Requires: pandas
"""
from pathlib import Path
import pandas as pd

INPUT = Path("practice-data.csv")
OUTPUT = Path("working_output.csv")
VALIDATION_OUTPUT = Path("validation-results.csv")

def validate_dataset(data):
    if data is None or data.empty:
        return {"accepted": False, "reason": "Input is empty; no records to profile."}
    parsed = pd.to_datetime(data["updated_at"], utc=True, errors="coerce")
    duplicates = int(data["event_id"].duplicated().sum())
    invalid_timestamps = int(parsed.isna().sum())
    return {
        "accepted": duplicates == 0 and invalid_timestamps == 0,
        "rows": len(data),
        "duplicate_event_ids": duplicates,
        "invalid_timestamps": invalid_timestamps,
        "reason": "Validation completed."
    }

def main():
    if not INPUT.exists():
        raise FileNotFoundError(f"Could not find {INPUT}. Place it beside this script.")
    df = pd.read_csv(INPUT)
    required = ["event_id", "order_id", "updated_at", "region", "amount", "status"]
    missing_columns = [c for c in required if c not in df.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    # Save a separate working copy without altering source values.
    df.to_csv(OUTPUT, index=False)

    ts = pd.to_datetime(df["updated_at"], utc=True, errors="coerce")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Missing values by column:\\n", df.isna().sum())
    print("Duplicate rows:", int(df.duplicated().sum()))
    print("Unique event_id:", int(df["event_id"].nunique()))
    print("Duplicate event_id:", int(df["event_id"].duplicated().sum()))
    print("Unique order_id:", int(df["order_id"].nunique()))
    print("Invalid timestamps:", int(ts.isna().sum()))
    print("Timestamp range:", ts.min(), "to", ts.max())
    print("Timestamps in ascending order:", bool(ts.is_monotonic_increasing))
    print("Amount min/max/mean:", df["amount"].min(), df["amount"].max(), round(df["amount"].mean(), 2))
    print("\\nRegion counts:\\n", df["region"].value_counts())
    print("\\nStatus counts:\\n", df["status"].value_counts())

    normal = validate_dataset(df)
    empty = validate_dataset(df.iloc[0:0].copy())
    duplicate_test = df.copy()
    if len(duplicate_test) > 1:
        duplicate_test.loc[1, "event_id"] = duplicate_test.loc[0, "event_id"]
    duplicate = validate_dataset(duplicate_test)

    tests = [
        ["T01", "Normal input", "Accept; unique event_id; valid timestamps", str(normal), "PASS" if normal["accepted"] else "FAIL", "Console output and working_output.csv"],
        ["T02", "Missing or empty input", "Reject empty input", str(empty), "PASS" if not empty["accepted"] else "FAIL", "Empty-input guard result"],
        ["T03", "Duplicate event_id", "Reject duplicate key", str(duplicate), "PASS" if not duplicate["accepted"] else "FAIL", "Test-only duplicate copy result"],
    ]
    pd.DataFrame(tests, columns=["test_id","test_case","expected","observed","pass_fail","evidence"]).to_csv(VALIDATION_OUTPUT, index=False)
    print("\\nSaved:", OUTPUT, "and", VALIDATION_OUTPUT)

if __name__ == "__main__":
    main()
