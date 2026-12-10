"""
Exploratory Data Analysis (EDA) - Student Performance
This project uses a synthetic practice dataset. It does not contain real student records.
Run: python eda.py
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

DATA_FILE = "student_performance.csv"
OUTPUT_DIR = "."

if not os.path.exists(DATA_FILE):
    raise FileNotFoundError(
        f"{DATA_FILE} not found. Keep eda.py and student_performance.csv in the same folder."
    )

df = pd.read_csv(DATA_FILE)

print("\n===== DESCRIPTIVE STATISTICS: df.describe() =====")
print(df.describe())

print("\n===== DATASET INFORMATION: df.info() =====")
df.info()

print("\n===== MISSING VALUES: df.isnull().sum() =====")
print(df.isnull().sum())

# Five observations
numeric = df.select_dtypes(include="number")
corr = numeric.corr()
pairs = corr.where(np.triu(np.ones(corr.shape), k=1).astype(bool)).stack()
missing = df.isnull().sum()

print("\n===== FIVE OBSERVATIONS =====")
print(f"1. Dataset shape: {df.shape[0]} rows and {df.shape[1]} columns.")
print(f"2. Missing values: {missing[missing > 0].to_dict() or 'None'}.")
print(f"3. Average study hours: {df['Study_Hours'].mean():.2f}.")
print(f"4. Average final score: {df['Final_Score'].mean():.2f}.")
if not pairs.empty:
    strongest = pairs.abs().idxmax()
    print(
        f"5. Strongest absolute numeric correlation: {strongest[0]} and "
        f"{strongest[1]} (r = {pairs.loc[strongest]:.2f})."
    )

# Distribution of every numeric column
df[numeric.columns].hist(figsize=(14, 10), bins=15)
plt.suptitle("Distribution of Numeric Columns", y=1.02)
plt.tight_layout()
plt.savefig("numeric_distributions.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close("all")

# Correlation heatmap
plt.figure(figsize=(10, 7))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", vmin=-1, vmax=1)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("correlation_heatmap.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close()

# Top 10 category counts (Course is the selected categorical column)
plt.figure(figsize=(9, 5))
df["Course"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 Course Categories")
plt.xlabel("Course")
plt.ylabel("Number of Students")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("top10_categories.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close()

print("\nEDA completed. Three chart images have been saved.")
