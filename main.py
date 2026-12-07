print("Hello! Python is working.")
print("AICTE Week 2 Project Started Successfully!")
# ==========================================
# AICTE INTERNSHIP - WEEK 2
# PYTHON FOR DATA ANALYSIS
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

print("=" * 55)
print("       AICTE INTERNSHIP - WEEK 2 PROJECT")
print("             PYTHON FOR DATA ANALYSIS")
print("=" * 55)

# Create output folder
os.makedirs("output", exist_ok=True)

# ==========================================
# QUESTION 1: LOAD CSV AND DISPLAY BASIC INFO
# ==========================================

print("\nQUESTION 1: LOAD CSV AND BASIC INFORMATION")

df = pd.read_csv("sales_data.csv")

print("\nFirst Five Rows:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nDataset Shape:")
print(df.shape)

print("\nStatistical Summary:")
print(df.describe())

print("\nColumn Names:")
print(df.columns.tolist())


# ==========================================
# QUESTION 2: HANDLE MISSING VALUES
# AND DUPLICATES
# ==========================================

print("\nQUESTION 2: DATA CLEANING")

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

print("\nDuplicate Rows Before Cleaning:")
print(df.duplicated().sum())

# Fill missing Quantity with median
df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].median()
)

# Calculate missing Revenue
df["Revenue"] = df["Revenue"].fillna(
    df["Quantity"] * df["UnitPrice"]
)

# Remove duplicate rows
df = df.drop_duplicates()

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nDuplicate Rows After Cleaning:")
print(df.duplicated().sum())

print("\nCleaned Dataset:")
print(df)


# ==========================================
# QUESTION 3: GROUP BY CATEGORY
# AND CALCULATE TOTAL REVENUE
# ==========================================

print("\nQUESTION 3: TOTAL REVENUE BY CATEGORY")

category_revenue = df.groupby(
    "Category"
)["Revenue"].sum()

print(category_revenue)

# Save category revenue
category_revenue.to_csv(
    "output/category_revenue.csv"
)


# ==========================================
# QUESTION 4: SORT DATA BY MULTIPLE COLUMNS
# ==========================================

print("\nQUESTION 4: SORT DATA")

sorted_data = df.sort_values(
    by=["Category", "Revenue"],
    ascending=[True, False]
)

print(sorted_data)

sorted_data.to_csv(
    "output/sorted_data.csv",
    index=False
)


# ==========================================
# QUESTION 5: CORRELATION MATRIX
# ==========================================

print("\nQUESTION 5: CORRELATION MATRIX")

numeric_data = df[
    ["Quantity", "UnitPrice", "Revenue"]
]

correlation_matrix = numeric_data.corr()

print(correlation_matrix)

# Visualize correlation matrix
plt.figure(figsize=(8, 6))

plt.imshow(
    correlation_matrix,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.colorbar(label="Correlation")

plt.xticks(
    range(len(correlation_matrix.columns)),
    correlation_matrix.columns
)

plt.yticks(
    range(len(correlation_matrix.columns)),
    correlation_matrix.columns
)

plt.title("Sales Data Correlation Matrix")

plt.tight_layout()

plt.savefig("output/correlation_matrix.png")

plt.show()


# ==========================================
# SAVE FINAL CLEANED DATASET
# ==========================================

df.to_csv(
    "output/cleaned_sales_data.csv",
    index=False
)

print("\n" + "=" * 55)
print("       PROJECT COMPLETED SUCCESSFULLY!")
print("=" * 55)

print("\nGenerated Files:")
print("1. cleaned_sales_data.csv")
print("2. category_revenue.csv")
print("3. sorted_data.csv")
print("4. correlation_matrix.png")

print("\nThank You!")
