import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("discretized_placementdata.csv")

print("\n" + "="*60)
print("        TASK 7: FEATURE EXTRACTION & SELECTION")
print("="*60)

# -------------------------------------------------
# 1. Feature Extraction (Create New Feature)
# -------------------------------------------------

if all(col in df.columns for col in ["Internships", "Projects"]):

    df["Practical_Experience"] = df["Internships"] + df["Projects"]

    print("\nNew Feature Created: Practical_Experience")
    print("\nSample Records:")
    print(df[["Internships", "Projects", "Practical_Experience"]].head())

# -------------------------------------------------
# 2. Feature Selection (Select Important Features)
# -------------------------------------------------

selected_features = [
    "CGPA",
    "AptitudeTestScore",
    "SoftSkillsRating",
    "Practical_Experience",
    "PlacementStatus"
]

available_features = [col for col in selected_features if col in df.columns]

df_selected = df[available_features]

print("\nSelected Important Features:")
for col in df_selected.columns:
    print(" -", col)

print("\nPreview of Selected Dataset:")
print(df_selected.head())

# Save selected dataset
df_selected.to_csv("selected_features_placementdata.csv", index=False)

print("\n" + "="*60)
print("     FEATURE EXTRACTION & SELECTION COMPLETED")
print("="*60)
