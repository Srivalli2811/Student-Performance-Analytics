"""
Student Performance Analytics Project
Step 2: Load cleaned data into a SQL database (SQLite)

This script takes the cleaned CSV (output of analysis.py) and loads it
into a real SQLite database so we can run SQL queries on it.
"""
import sqlite3
import pandas as pd

# Load the cleaned dataset (produced by analysis.py)
df = pd.read_csv('students_performance_cleaned.csv')

# Connect to (or create) the SQLite database file
conn = sqlite3.connect('students.db')

# Write the dataframe into a table called "students"
# if_exists='replace' means: if this table already exists, overwrite it
df.to_sql('students', conn, if_exists='replace', index=False)

print(f"Loaded {len(df)} rows into students.db, table 'students'")

conn.close()
