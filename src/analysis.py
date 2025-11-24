import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Read database
con = sqlite3.connect("../database/students.db")
df = pd.read_sql("SELECT * FROM students", con)
con.close()

print("Data Loaded Successfully!")
print(df.head())

# -----------------------------
# 1. Average Exam Score
# -----------------------------
avg_exam = df['ExamScore'].mean()
print("\nAverage Exam Score:", avg_exam)

# -----------------------------
# 2. Study Hours vs Exam Score
# -----------------------------
plt.scatter(df['StudyHours'], df['ExamScore'])
plt.xlabel("Study Hours")
plt.ylabel("Exam Score")
plt.title("Study Hours vs Exam Score")
plt.show()

# -----------------------------
# 3. Attendance vs Final Score
# -----------------------------
plt.scatter(df['Attendance'], df['FinalScore'])
plt.xlabel("Attendance (%)")
plt.ylabel("Final Score")
plt.title("Attendance vs Final Score")
plt.show()

# -----------------------------
# 4. Average Score by Gender
# -----------------------------
gender_avg = df.groupby("Gender")['FinalScore'].mean()

gender_avg.plot(kind='bar')
plt.title("Average Final Score by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Score")
plt.show()

print("\nAnalysis completed!")
