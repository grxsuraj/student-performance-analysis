import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker()
n = 3000  # number of students

rows = []

for i in range(n):
    name = fake.name()
    gender = random.choice(["Male", "Female"])
    city = fake.city()

    study_hours = abs(np.random.normal(3, 1.5))   # avg 3 hours/day
    attendance = random.randint(50, 100)          # %
    assignment_score = random.randint(20, 100)
    exam_score = random.randint(20, 100)

    # introduce some missing values
    if random.random() < 0.03:
        exam_score = None

    rows.append([
        name, gender, city, round(study_hours, 2),
        attendance, assignment_score, exam_score
    ])

df = pd.DataFrame(rows, columns=[
    "Name", "Gender", "City", "StudyHours",
    "Attendance", "AssignmentScore", "ExamScore"
])

df.to_excel("../data/students_raw.xlsx", index=False)
print("Dataset created: students_raw.xlsx")
