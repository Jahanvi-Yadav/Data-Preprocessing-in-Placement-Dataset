import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("placementdata.csv")

print("\n===== TASK 4: DATA TRANSFORMATION =====")

# ---------------------------------
# 1️⃣ Min-Max Normalization (CGPA)
# ---------------------------------

if "CGPA" in df.columns:
    df["CGPA_Normalized"] = (
        (df["CGPA"] - df["CGPA"].min()) /
        (df["CGPA"].max() - df["CGPA"].min())
    )

    print("\nCGPA Normalization Completed.")
    print(df[["CGPA", "CGPA_Normalized"]].head())

# ---------------------------------
# 2️⃣ Create New Feature
# ---------------------------------

required_cols = ["CGPA", "Internships", "AptitudeTestScore"]



if all(col in df.columns for col in required_cols):
    df["Overall_Score"] = (
        df["CGPA"] +
        df["Internships"] +
        df["AptitudeTestScore"]
    ) / 3

    print("\nNew Feature 'Overall_Score' Created.")
    print(df[["Overall_Score"]].head())

# Save transformed dataset
df.to_csv("transformed_placementdata.csv", index=False)

print("\nData Transformation Completed Successfully.")