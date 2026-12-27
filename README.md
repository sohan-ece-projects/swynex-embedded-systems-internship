# SWYNEX Embedded Systems Internship — Task 1: Define Interfaces

## Project Overview

This task defines a CSV file-based interface for a simulated sensor-monitoring dataset. The supplied practice data is fictional and is used only for learning and validation.

## Interface

The input file is `practice-data.csv`.

The interface uses these six fields:

- `sample_id`
- `timestamp`
- `sensor`
- `value`
- `threshold`
- `status`

The field names must be preserved. The supplied data dictionary is the reference for field meanings and units. Do not assume a physical unit where the source does not specify one.

## Repository Contents

The repository contains:

- `task1-interface-specification.md`
- `README.md`
- `validation-results.csv`
- `practice-data.csv`
- `data-dictionary.csv`
- `validation-template.csv`
- `practice-data-t02.csv`
- `practice-data-t03.csv`
- `T02-missing-value-evidence.png`
- `T03-validation-evidence.png`

The original input files are kept unchanged. Modified test inputs are stored separately and clearly labelled.

## How to Review and Reproduce the Work

1. Open `task1-interface-specification.md`.
2. Review `practice-data.csv` and `data-dictionary.csv`.
3. Check that the CSV header contains all six required field names.
4. Review the validation cases in `validation-results.csv`.
5. Execute each case using a separate test input.
6. Record the observed result and attach evidence.

## Validation Results

Three validation cases were executed:

| Test ID | Test Case | Status |
|---|---|---|
| T01 | Normal Input Validation | Passed |
| T02 | Missing Input Validation | Passed |
| T03 | Unsupported Sensor Category | Passed |

Evidence screenshots are included in the repository.

## Assumptions and Limitations

- The dataset is synthetic practice data, not live sensor telemetry.
- The CSV file is the interface; physical sensor wiring is not required.
- Do not infer units for `value` or `threshold` unless the supplied data dictionary explicitly defines them.
- Do not assign undocumented meanings to status values.
- This task documents the interface and its validation checks; it does not claim to be a production-ready monitoring system.

## Evidence

Readable screenshots are provided for the executed validation cases. No credentials, personal information, or unrelated private data are included.
