import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("transformed_placementdata.csv")

print("\n" + "="*60)
print("                 TASK 5: DATA REDUCTION")
print("="*60)

# -------------------------------
# 1. Attribute Reduction
# -------------------------------

print("\nOriginal Number of Columns:", len(df.columns))
print("\nColumn Names:")
for col in df.columns:
    print(" -", col)

if "StudentID" in df.columns:
    df = df.drop(columns=["StudentID"])
    print("\nAttribute 'StudentID' removed for dimensionality reduction.")

print("\nUpdated Number of Columns:", len(df.columns))

# -------------------------------
# 2. Record Reduction (Outlier Removal using IQR)
# -------------------------------

if "CGPA" in df.columns:
    Q1 = df["CGPA"].quantile(0.25)
    Q3 = df["CGPA"].quantile(0.75)
    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    before = df.shape[0]

    df = df[(df["CGPA"] >= lower_bound) &
            (df["CGPA"] <= upper_bound)]

    after = df.shape[0]

    print("\nOutlier Detection (IQR Method):")
    print("Q1           :", round(Q1, 2))
    print("Q3           :", round(Q3, 2))
    print("IQR          :", round(IQR, 2))
    print("Lower Bound  :", round(lower_bound, 2))
    print("Upper Bound  :", round(upper_bound, 2))

    print("\nRecords Before:", before)
    print("Records After :", after)

# Save reduced dataset
df.to_csv("reduced_placementdata.csv", index=False)

print("\n" + "="*60)
print("        DATA REDUCTION COMPLETED SUCCESSFULLY")
print("="*60)
