# SWYNEX Internship – Task 02: Simulate Firmware

## 1. Project Overview

This project implements simulated sensor reading and threshold-based state detection using Python. It processes sensor data from a CSV file and determines whether each sensor value is above, below, or equal to its threshold.

## 2. Tools Used

- Python
- Google Colab
- Pandas Library
- CSV Files

## 3. Input Files

- `practice-data-1.csv` – Contains 24 synthetic sensor records.
- `data-dictionary-2.csv` – Describes the fields and their meanings.

## 4. Setup Instructions

1. Open Google Colab.
2. Upload the input CSV file and the Python simulator file.
3. Ensure that the input filename is `practice-data-1.csv`.
4. Execute `simulator (1).py`.
5. The program reads the input data, performs threshold comparison and generates `simulated-output.csv`.

## 5. Simulation Logic

The simulator reads sensor values and compares each value with its corresponding threshold.

Three possible states are generated:

- `ABOVE_THRESHOLD` – When the sensor value is greater than the threshold.
- `BELOW_THRESHOLD` – When the sensor value is less than the threshold.
- `AT_THRESHOLD` – When the sensor value is equal to the threshold.

The generated state is stored in a new column named `simulated_state`.

The original input columns are preserved.

## 6. Validation Results

Three validation cases were performed:

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal Input | PASS |
| T02 | Missing Value | PASS |
| T03 | Invalid Value | PASS |

### Normal Input Results

- Total records: 24
- Above threshold: 13
- Below threshold: 11
- At threshold: 0

### Missing Value Test

The simulator detected a missing numeric value and raised a ValueError.

### Invalid Value Test

The simulator detected a non-numeric value and raised a ValueError.

## 7. Assumptions

- The input data is synthetic and intended for practice.
- Sensor values and thresholds are expected to be numeric.
- The comparison is based on the greater than, less than and equal to conditions.
- Missing or invalid numeric values are not replaced with zero.
- The original status field is preserved and is not used to determine the threshold state.

## 8. Limitations

- This is a software-based simulation, not a real hardware firmware implementation.
- No physical sensors or microcontroller are connected.
- The simulator stops execution when missing or invalid numeric values are detected.
- The simulation uses predefined CSV data rather than live sensor readings.

## 9. Project Output

The simulator generates `simulated-output.csv`, containing the original sensor records and the additional `simulated_state` column.

## 10. Evidence
Validation and simulator execution screenshots are available in the `Task-02-Simulate-Firmware` directory.

- `test-T01.png` – Normal input validation
- `test-T02.png` – Missing value validation
- `test-T03.png` – Invalid value validation
- `simulator-1.py.JPG` – Simulator execution evidence
- `simulator-missing-test.py.JPG` – Missing value test evidence
- `simulator-invalid-test.py.JPG` – Invalid value test evidence

**Project:** SWYNEX Embedded Systems Internship  
**Task:** Task 02 – Simulate Firmware  
**Environment:** Python / Google Colab
