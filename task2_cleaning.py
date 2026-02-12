import pandas as pd
import numpy as np

df = pd.read_csv("placementdata.csv")


print("\n===== TASK 2: DATA CLEANING =====")

# 1. Check Missing Values Before Cleaning
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# 2. Fill Missing Numerical Values with Mean (if any)
numeric_cols = df.select_dtypes(include=np.number).columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

# 3. Fill Missing Categorical Values with Mode (if any)
categorical_cols = df.select_dtypes(exclude=np.number).columns
for col in categorical_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# 4. Remove Duplicate Records
before = df.shape[0]
df = df.drop_duplicates()
after = df.shape[0]

print("\nRecords Before Removing Duplicates:", before)
print("Records After Removing Duplicates:", after)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nData Cleaning Completed Successfully.")
df.to_csv("cleaned_placementdata.csv", index=False)
