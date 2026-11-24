import csv
import random
import pandas as pd

'''students = [
    [1, "Alice", 20, "A"],
    [2, "Bob", 21, "B"],
    [3, "Charlie", 22, "C"]
]

with open ("data/students.csv", "w", newline="", encoding="utf-8-sig") as csvfile:
    writer=csv.writer(csvfile, dilimiter=";")
    writer.writerow(["id", "name", "age", "grade"])
    writer.writerows(students)'''

obj = pd.read_csv("data/studentsData.csv", delimiter=";")

print(obj.iloc[67])
print(obj[obj["age"] >= 25])

obj.to_csv("data/students_urok2.csv", index=False, sep=":", encoding="utf-8-sig")
