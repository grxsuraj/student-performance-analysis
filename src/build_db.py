import pandas as pd
import sqlite3

# Load the cleaned data
df = pd.read_excel("../data/students_cleaned.xlsx")

# Create / Connect to database
con = sqlite3.connect("../database/students.db")

# Save dataframe into SQL table
df.to_sql("students", con, if_exists="replace", index=False)

con.close()

print("Database created successfully!")
