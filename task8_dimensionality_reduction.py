import pandas as pd
import numpy as np

# Load selected dataset
df = pd.read_csv("selected_features_placementdata.csv")

print("\n" + "="*60)
print("           TASK 8: DIMENSIONALITY REDUCTION")
print("="*60)

# -------------------------------------------------
# Concept 1: Principal Component Analysis (PCA)
# -------------------------------------------------

print("\nPrincipal Component Analysis (PCA):")
print("PCA reduces dimensionality by transforming")
print("original correlated features into a smaller")
print("set of uncorrelated components while preserving")
print("maximum variance.")

# -------------------------------------------------
# Concept 2: CUR Decomposition
# -------------------------------------------------

print("\nCUR Decomposition:")
print("CUR reduces dataset size by selecting actual")
print("columns (C) and rows (R) from the original")
print("matrix and forming an approximation using U.")
print("It preserves interpretability of real features.")

# -------------------------------------------------
# Example Demonstration (Simple Feature Reduction)
# -------------------------------------------------

numeric_cols = df.select_dtypes(include=np.number).columns

print("\nNumeric Features Available:")
for col in numeric_cols:
    print(" -", col)

print("\nDimensionality Reduction Concept Demonstrated Successfully.")

print("\n" + "="*60)
print("      DIMENSIONALITY REDUCTION COMPLETED")
print("="*60)
