import pandas as pd
import numpy as np

# Load the raw dataset
df = pd.read_excel("../data/students_raw.xlsx")

# 1. Remove duplicate rows
df.drop_duplicates(inplace=True)

# 2. Fill missing ExamScore values with the median score
df['ExamScore'] = df['ExamScore'].fillna(df['ExamScore'].median())

# 3. Fix study hours (if values too large/small)
df['StudyHours'] = df['StudyHours'].clip(0, 12)

# 4. Ensure attendance is between 0 and 100
df['Attendance'] = df['Attendance'].clip(0, 100)

# 5. Add Final Score (70% exam + 30% assignment)
df['FinalScore'] = (df['ExamScore'] * 0.7) + (df['AssignmentScore'] * 0.3)

# Save the cleaned dataset
df.to_excel("../data/students_cleaned.xlsx", index=False)

print("Cleaning completed! Clean file saved as students_cleaned.xlsx")
