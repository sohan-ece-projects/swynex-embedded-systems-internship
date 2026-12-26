SWYNEX Embedded Systems Internship — Task 1: Define Interfaces
Project overview
This task defines a CSV file-based interface for a simulated sensor-monitoring dataset. The supplied practice data is fictional and is used only for learning and validation.
Interface
The input is practice-data.csv. The interface uses these six fields:
sample_id
timestamp
sensor
value
threshold
status
The field names must be preserved. The supplied data dictionary should be treated as the reference for field meaning and units. Do not assume a physical unit where the source does not specify one.
Repository contents
Recommended structure:
swynex-embedded-systems-internship/
└── Task-1-Define-Interfaces/
    ├── interface-specification.md
    ├── README.md
    ├── validation-results.csv
    ├── practice-data.csv
    └── data-dictionary.csv
Keep the supplied input files unchanged. If you create modified or synthetic test inputs, label them clearly and keep them separate from the original files.
How to review and reproduce the work
Open interface-specification.md.
Review practice-data.csv and data-dictionary.csv.
Check that the CSV header contains the six required field names.
Review the validation cases in validation-results.csv.
Execute each case using a separate copy or clearly labelled test input.
Record the actual observed result and add evidence (for example, a screenshot or a short log).
Mark a test as Passed only when the observed result matches the expected result and evidence is available.
Validation status
Validation is pending until the tests have been executed and their observed results and evidence have been recorded. The test cases in the CSV are planned checks, not claims that the tests have passed.
Assumptions and limitations
The dataset is synthetic practice data, not live sensor telemetry.
The CSV file is the interface; this task does not require physical sensor wiring.
Do not infer units for value or threshold unless the supplied data dictionary explicitly defines them.
Do not assign undocumented meanings to status values.
This task documents the interface and its checks; it does not claim a production-ready monitoring system.
Evidence
Add readable screenshots or logs for each executed validation case. Do not include credentials, personal information, or unrelated private data.
