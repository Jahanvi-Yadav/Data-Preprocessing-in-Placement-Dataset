import pandas as pd
import numpy as np

df = pd.read_csv("placementdata.csv")
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("cleaned_placementdata.csv")

print("\n===== TASK 3: DATA INTEGRATION =====")

# -------------------------------
# Create Second Dataset (Example)
# -------------------------------

extra_data = {
    "StudentID": df["StudentID"],
    "Department": np.random.choice(["IT", "CE", "ME", "EC"], size=len(df)),
    "CollegeName": np.random.choice(["ABC College", "XYZ Institute"], size=len(df))
}

df2 = pd.DataFrame(extra_data)

print("\nSecond Dataset Preview:")
print(df2.head())

# -------------------------------
# Merge Both Datasets
# -------------------------------

merged_df = pd.merge(df, df2, on="StudentID", how="inner")

print("\nMerged Dataset Preview:")
print(merged_df.head())

print("\nMerged Dataset Shape:")
print(merged_df.shape)

# Save merged dataset
merged_df.to_csv("integrated_placementdata.csv", index=False)

print("\nData Integration Completed Successfully.")
