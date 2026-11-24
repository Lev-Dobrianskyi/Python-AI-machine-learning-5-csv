import random
import csv

FIRST_NAMES = [
    "Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Grace", "Henry",
    "Ivy", "Jack", "Karen", "Leo", "Mia", "Nick", "Olivia", "Paul",
    "Quinn", "Rose", "Sam", "Tina", "Uma", "Victor", "Wendy", "Xander",
    "Yara", "Zack"
]

GRADES = [1,2,3,4,5]


def generate_students(count=100, min_age=18, max_age=30, seed=None):
    """
    Генерує список студентів у форматі [id, ім'я, вік, оцінка].

    :param count: кількість записів
    :param min_age: мінімальний вік
    :param max_age: максимальний вік
    :param seed: значення для відтворюваності результату (None — випадково)
    :return: список списків
    """
    rng = random.Random(seed)

    return [
        [i, rng.choice(FIRST_NAMES), rng.randint(min_age, max_age), rng.choice(GRADES)]
        for i in range(1, count + 1)
    ]


students = generate_students(count=100, seed=42)
print("---------------Task 1---------------")
with open("data/studentsNew.csv", "w", newline="", encoding="utf-8-sig") as csvfile:
    writer = csv.writer(csvfile, delimiter=";")
    writer.writerow(["id", "name", "age", "grade"])
    for student in students:
        writer.writerow(student)

print("---------------Task 2---------------")
with open("data/studentShortData.csv", "w", newline="", encoding="utf-8-sig") as csvfile:
    writer = csv.writer(csvfile, delimiter=",")
    writer.writerow(["id", "name", "age", "grade"])
    for i in range(0, 10):
        writer.writerow(student)

print("---------------Task 3---------------")
with open ("data/studentsData.csv", "r", encoding="utf-8-sig") as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row)

print("---------------Task 4---------------")
with open ("data/studentsData.csv", "r", encoding="utf-8-sig") as csvfile:
    reader = csv.reader(csvfile, delimiter=",")
    for row in reader:
        print(row[1])

print("---------------Task 5---------------")
with open ("data/studentsData.csv", "r", encoding="utf-8-sig") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        if int(row["age"]) > 20 and (row["grade"] == "A" or row["grade"] == "B"):
            print(row)