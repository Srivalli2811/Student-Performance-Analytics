"""
Student Performance Analytics Project
Step 1: Data Cleaning & Exploratory Analysis using Pandas
"""
import pandas as pd

# --- Load data ---
df = pd.read_csv('students_performance.csv')
print(f"Initial shape: {df.shape}")

# --- Data Cleaning ---
# 1. Check & remove duplicates
dupes = df.duplicated().sum()
print(f"Duplicate rows found: {dupes}")
df = df.drop_duplicates().reset_index(drop=True)
print(f"Shape after removing duplicates: {df.shape}")

# 2. Check for missing values
print(f"\nMissing values per column:\n{df.isnull().sum()}")
# (none found in this dataset, but always check)

# 3. Create derived column: average score (useful for overall performance view)
df['average_score'] = df[['math score', 'reading score', 'writing score']].mean(axis=1).round(1)

# 4. Create a pass/fail flag (assume passing = 40+ in all subjects) — useful for dashboard KPI
df['result'] = df.apply(
    lambda row: 'Pass' if (row['math score'] >= 40 and row['reading score'] >= 40 and row['writing score'] >= 40)
    else 'Fail', axis=1
)

# --- Exploratory Analysis ---
print("\n--- Overall Score Stats ---")
print(df[['math score', 'reading score', 'writing score', 'average_score']].describe())

print("\n--- Average score by Gender ---")
print(df.groupby('gender')['average_score'].mean().round(2))

print("\n--- Average score by Test Preparation ---")
print(df.groupby('test preparation course')['average_score'].mean().round(2))

print("\n--- Average score by Parental Education ---")
print(df.groupby('parental level of education')['average_score'].mean().round(2).sort_values())

print("\n--- Average score by Lunch Type ---")
print(df.groupby('lunch')['average_score'].mean().round(2))

print("\n--- Pass rate by Race/Ethnicity ---")
print(df.groupby('race/ethnicity')['result'].apply(lambda x: (x == 'Pass').mean() * 100).round(1))

# --- Export cleaned dataset for Excel dashboard ---
df.to_csv('students_performance_cleaned.csv', index=False)
print("\nCleaned dataset exported to students_performance_cleaned.csv")
print(f"Final shape: {df.shape}")
