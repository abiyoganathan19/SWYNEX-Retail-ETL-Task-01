# Retail ETL (Simulated) — Task 01: Profile Source Data

## Purpose
Profile the supplied synthetic retail practice dataset, focusing on `event_id` key uniqueness and `updated_at` timestamps.

## Files
- `practice-data.csv` — original supplied input (unchanged).
- `data-dictionary.csv` — supplied field definitions.
- `working_output.csv` — separate working copy; source values and field names preserved.
- `profile-report.docx` — profiling findings, assumptions, decisions and limitations.
- `validation-results.csv` — three validation cases with expected and observed results.
- `profile_source_data.py` — reproducible Python/Pandas workflow.
- `submission-checklist.pdf`, `task-brief.pdf`, `learning-guide.pdf` — supplied task references.

## Setup and run
1. Install Python 3 and pandas: `python -m pip install pandas`
2. Keep `profile_source_data.py` and `practice-data.csv` in the same folder.
3. Run: `python profile_source_data.py`
4. The script writes `working_output.csv` and `validation-results.csv`.

## Assumptions and decisions
- `event_id` is treated as the primary event key because the task explicitly asks for key uniqueness.
- `order_id` is also profiled for uniqueness, but no separate business rule about order reuse was supplied.
- `event_id` and `order_id` remain text identifiers; they are not converted to numbers.
- `updated_at` is interpreted as an ISO-8601 timestamp. The `Z` suffix indicates UTC.
- `amount` is retained as supplied. No currency or unit was specified in the data dictionary.
- Region and status values are profiled as observed; no authoritative allowed-value list was supplied.
- The working output is a copy because no data-quality defects requiring correction were found. No missing values are filled and no records are deleted.

## Validation
- T01: Normal dataset — accepted when event IDs are unique and timestamps parse.
- T02: Empty dataset — rejected with an explicit empty-input message.
- T03: Duplicate event ID — rejected using a test-only copy. The original file is not changed.

## Limitations
- This is a small synthetic practice dataset, not production retail data.
- The supplied dictionary does not define currency, valid amount bounds, allowed region/status enumerations, or whether order IDs must be globally unique in a real system.
- Validation tests demonstrate the stated task constraints only; they do not establish broader business correctness.
