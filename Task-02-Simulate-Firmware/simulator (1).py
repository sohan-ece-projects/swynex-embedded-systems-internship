
import pandas as pd

# Read input CSV
data = pd.read_csv("practice-data-1.csv")

# Check required columns
required_columns = [
    "sample_id",
    "sensor",
    "value",
    "threshold"
]

for column in required_columns:
    if column not in data.columns:
        raise ValueError(f"Missing column: {column}")

# Check numeric values
data["value"] = pd.to_numeric(
    data["value"], errors="coerce"
)

data["threshold"] = pd.to_numeric(
    data["threshold"], errors="coerce"
)

if data[["value", "threshold"]].isnull().any().any():
    raise ValueError("Missing or invalid numeric value detected")

# Simulate threshold logic
def check_state(row):

    if row["value"] > row["threshold"]:
        return "ABOVE_THRESHOLD"

    elif row["value"] < row["threshold"]:
        return "BELOW_THRESHOLD"

    else:
        return "AT_THRESHOLD"

data["simulated_state"] = data.apply(
    check_state, axis=1
)

# Save output
data.to_csv("simulated-output.csv", index=False)

print("Firmware Simulation Completed")
print(data)
