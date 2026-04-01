# Grade Evaluator & Archiver (Lab 1)

## Project Overview
This project is an automated system for managing student academic records. It consists of a Python application that performs complex grade calculations and a Bash script that handles file organization and logging. 

This system was built to ensure that student performance is evaluated based on specific weightings (60% Formative / 40% Summative) and category-specific pass thresholds.

## Requirements
- **Python**: Version 3.x
- **Environment**: A Unix-compliant terminal (Linux, macOS) or Git Bash (Windows).

## Project Files
1. **`grade-evaluator.py`**: The core logic engine. It validates scores, calculates weighted GPAs, determines pass/fail status, and identifies assignments eligible for resubmission.
2. **`organizer.sh`**: An automation script that creates an archive, renames the current data with a timestamp, resets the workspace, and logs the operation.
3. **`grades.csv`**: The source data file containing assignment names, groups, scores, and weights.
4. **`organizer.log`**: A persistent log file that tracks every time the archival process is run.

## How to Run

### Step 1: Grade Evaluation
Run the Python script to process the current student data. In your terminal, type:

    python3 grade-evaluator.py

- Enter `grades.csv` when prompted for the filename.
- The script will display the Final Grade, GPA, Pass/Fail Status, and any eligible resubmissions.

### Step 2: Archiving & Cleanup
Once the evaluation is complete, use the shell script to "file away" the data. In your terminal, type:

    bash organizer.sh

- **What happens:** The script moves your `grades.csv` to an `archive/` folder, renames it with the current date/time, creates a fresh empty `grades.csv`, and adds a record to `organizer.log`.

## Academic Logic Applied
- **Grade Validation**: All scores must be between 0 and 100.
- **Weight Enforcement**: Formative assignments must total 60%; Summative must total 40%.
- **GPA Formula**: `(Total Grade / 100) * 5.0`
- **Pass Criteria**: A student must achieve at least 50% in the Formative category **AND** 50% in the Summative category.
- **Resubmission**: If a student fails, the program automatically identifies the failed Formative assignment with the highest weight.