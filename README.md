# Retail ETL – Source Data Profiling

**SWYNEX Data Engineering Internship | Task 01**

## Project Overview
This project focuses on profiling a simulated retail dataset using Python and Pandas. The objective is to examine data quality, event key uniqueness, and timestamp validity.

## Technologies Used
- Python 3.14
- Pandas 3.1.2
- CSV
- GitHub

## Dataset Overview
- Total Records: 160
- Total Columns: 6
- Missing Values: 0
- Duplicate Rows: 0
- Unique Event IDs: 160
- Invalid Timestamps: 0

## Key Activities
1. Source data inspection
2. Event ID and Order ID uniqueness checks
3. Timestamp validation
4. Missing value analysis
5. Dataset profiling
6. Validation testing

## Validation Results

| Test Case | Result |
|---|---|
| Normal Input | PASS |
| Empty Input | PASS |
| Duplicate Event ID | PASS |

## Project Files
- `profile_source_data.py` – Python profiling script
- `practice-data.csv` – Original practice dataset
- `working_output.csv` – Working output
- `data-dictionary.csv` – Dataset field definitions
- `validation-results.csv` – Validation test results
- `validation-evidence.txt` – Validation evidence
- `profile-report.docx` – Final profile report

## How to Run

Install Pandas:

```bash
python -m pip install pandas
```

Run the script:

```bash
python profile_source_data.py
```

On systems using the Python launcher, use `py -3.14` before the commands.

## Conclusion
The profiling process confirmed that all 160 event IDs are unique and all timestamps are valid. Three validation test cases passed successfully.

**Note:** This is a simulated educational project using supplied practice data.
