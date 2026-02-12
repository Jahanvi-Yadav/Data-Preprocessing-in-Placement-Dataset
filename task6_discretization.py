import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("reduced_placementdata.csv")

print("\n" + "="*60)
print("              TASK 6: DATA DISCRETIZATION")
print("="*60)

# -------------------------------------------------
# 1. Discretization of CGPA (Binning Method)
# -------------------------------------------------

if "CGPA" in df.columns:

    bins = [0, 6, 8, 10]
    labels = ["Low", "Medium", "High"]

    df["CGPA_Category"] = pd.cut(
        df["CGPA"],
        bins=bins,
        labels=labels,
        include_lowest=True
    )

    print("\nCGPA Discretization Applied Successfully.")
    print("\nSample Records:")
    print(df[["CGPA", "CGPA_Category"]].head())

    print("\nCategory Distribution:")
    print(df["CGPA_Category"].value_counts())

# -------------------------------------------------
# 2. Concept Hierarchy on SSC_Marks
# -------------------------------------------------

if "SSC_Marks" in df.columns:

    bins_marks = [0, 50, 75, 100]
    labels_marks = ["Average", "Good", "Excellent"]

    df["SSC_Category"] = pd.cut(
        df["SSC_Marks"],
        bins=bins_marks,
        labels=labels_marks,
        include_lowest=True
    )

    print("\nConcept Hierarchy Applied on SSC_Marks.")
    print("\nSample Records:")
    print(df[["SSC_Marks", "SSC_Category"]].head())

    print("\nSSC Category Distribution:")
    print(df["SSC_Category"].value_counts())

# Save updated dataset
df.to_csv("discretized_placementdata.csv", index=False)

print("\n" + "="*60)
print("         DATA DISCRETIZATION COMPLETED")
print("="*60)
