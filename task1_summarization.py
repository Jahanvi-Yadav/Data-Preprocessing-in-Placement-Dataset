import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("placementdata.csv")

print("\n===== TASK 1: DATA SUMMARIZATION =====")

# 1. First 5 rows
print("\nFirst 5 Rows of Dataset:")
print(df.head())

# 2. Dataset Shape (Rows & Columns)
print("\nDataset Shape (Rows, Columns):")
print(df.shape)

# 3. Dataset Info
print("\nDataset Information:")
print(df.info())

# 4. Statistical Summary (Numerical Columns)
print("\nStatistical Summary:")
print(df.describe())

# 5. Check Data Types
print("\nData Types of Each Column:")
print(df.dtypes)

# 6. Total Missing Values
print("\nMissing Values in Each Column:")
print(df.isnull().sum())