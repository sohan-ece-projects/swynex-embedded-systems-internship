SWYNEX Embedded Systems Internship
Task 01 --- Define Interfaces
Project: Simulated Sensor Monitor
Deliverable: Interface Specification
Input file: practice-data.csv
Specification status: Updated after validation
1. Purpose and scope
This document defines the interface for the simulated sensor-monitor project.
The supplied input is a CSV file containing fictional practice records. The interface in this task is therefore a CSV file-based data interface. This task does not require a physical Arduino connection, GPIO pin assignment, I²C, SPI, UART or Bluetooth interface.
The objective is to document the input structure, data types, units, assumptions, constraints and known limitations so that another person can understand and reproduce the work.
2. Input interface
Property                            Specification
Interface type                      CSV file-based interface
Input file                          practice-data.csv
Format                              Comma-Separated Values (CSV)
Records in supplied practice file   24
Fields per record                   6
Character encoding                  To be confirmed if not specified by the supplied files
Header row                          Expected; verify against the original file before processing
The original input file must be preserved unchanged. Processing or testing should use a separate working copy.
3. Field specification
Field name        Proposed data     Meaning           Unit / format type
sample_id       String            Identifier for a  No physical unit sample record
timestamp       Date-time string  Time associated   ISO 8601; with the sample   supplied examples use UTC notation (Z)
sensor          String / category Sensor category   Expected associated with   categories are the record        voltage, current, and temperature
value           Numeric           Fictional sensor  Physical unit not reading           specified in the supplied dictionary
threshold       Numeric           Fictional         Physical unit not reference         specified in the threshold         supplied dictionary
status          String / category Recorded status   Supplied values label             include open, pending, and closed
Unit handling: The supplied materials describe the readings as fictional practice values and do not establish physical units for value or threshold. Do not label these values as volts (V), amperes (A), degrees Celsius (°C), or any other physical unit unless the source data is updated to specify that unit. For this task, record the unit as not specified.
4. Supported categories observed in the supplied practice data
Sensor categories
voltage
current
temperature
Status labels
open
pending
closed
These are the categories observed in the supplied practice material. The precise operational meaning of each status label is not defined in the supplied task documents. Do not infer that meaning.
5. Assumptions
Each sample_id is intended to identify one sample record.
The timestamp field represents the date and time of the sample.
Timestamp values ending in Z are interpreted as UTC.
value and threshold are intended to be numeric fields.
Sensor category values are expected to use the documented names.
Status values are categorical labels; their business meaning is not defined by the supplied brief.
Missing values must be identified and documented; they must not be silently replaced.
The supplied practice data is fictional and is not real client or production data.
The original input file is retained unchanged, and any edits or test data are stored separately.
6. Interface constraints and proposed checks
The following checks will be used during validation. They are proposed input-quality checks for this assignment and should not be mistaken for undocumented hardware specifications.
Field         Proposed check
sample_id   Must be present; check for duplicate identifiers timestamp   Must be present and parse as a date-time value sensor      Must be present and match an observed supported category value       Must be present and parse as a numeric value threshold   Must be present and parse as a numeric value status      Must be present and match an observed status label
No additional physical range limits are assumed because the supplied materials do not define them.
7. Validation plan
At least three validation cases are required by the Task Brief.
Test ID           Test case              Input condition   Expected result
T01               Normal input           A complete record Record is with valid field  accepted by the formats and       defined interface supported         checks category values
T02               Missing-input case     A required field, Missing input is such as value,  identified and is empty or       reported; it is absent            not silently replaced
T03               Constraint-violation   sensor contains Unsupported case                   a category not in category is the documented    identified and set               reported
Important: The table above records expected results and a validation plan only. The validation cases have been executed. The observed results, pass/fail outcomes, and evidence references are recorded in validation-results.csv.
8. Limitations and open questions
The supplied files do not specify physical units for value and threshold.
The supplied files do not define the operational meaning of open, pending, and closed.
The task describes a simulated data interface; physical sensor wiring and electrical characteristics are outside this task's scope.
The brief does not provide physical operating ranges for the sensor values.
Any additional test records must be clearly labelled as synthetic examples.
Any uncertainty about encoding, delimiter variations or optional fields should be resolved by inspecting the actual CSV files before implementation.
9. Reproducibility notes
To reproduce this work:
Keep the original practice-data.csv unchanged.
Keep the supplied data-dictionary.csv and validation-template.csv with the project materials.
Create a separate working copy for validation.
Apply the field definitions and checks documented above.
Record expected and observed results for each validation case.
Save readable screenshots or test logs as evidence.
Include the working files and a short README/report in the public project repository.
The three validation cases were executed using separate test inputs, and their results were recorded in validation-results.csv with supporting evidence.
11. Conclusion
The simulated sensor monitor uses a CSV file-based interface with six documented fields: sample_id, timestamp, sensor, value, threshold, and status. This specification records the field types, observed categories, unit limitations, assumptions, proposed constraints and validation plan. It provides the interface definition required for Task 01 while keeping unspecified details explicitly marked as unknown.
Document note: This specification was updated after executing the validation tests. The validation outcomes and supporting evidence are recorded separately in validation-results.csv.
