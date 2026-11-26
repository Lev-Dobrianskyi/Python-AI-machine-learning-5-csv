import pandas as pd

'''import random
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
        writer.writerow(student)'''

def addStudent(csvFile, name, age, grade):
    obj = pd.read_csv(csvFile, delimiter=";")
    id = obj["id"].max() + 1

    obj.iloc[len(obj)] = [id, name, age, grade]
    obj.to_csv(csvFile, index=False, sep=";", encoding="utf-8-sig")

    print("Succesfully created student")

def showAllStudents(csvFile):
    obj = pd.read_csv(csvFile, delimiter=";")
    print(obj)

def searchStudentByName(csvFile, name):
    obj = pd.read_csv(csvFile, delimiter=";")
    print(obj[obj["name"] == name])

def showHighScoringStudents(csvFile):
    obj = pd.read_csv(csvFile, delimiter=";")
    print(obj[obj["grade"] == 5])

def getAverageGrade(csvFile):
    obj = pd.read_csv(csvFile, delimiter=";")
    print(sum(obj["grade"])/len(obj["grade"]))
    
def deleteStudent(csvFile, id):
    obj = pd.read_csv(csvFile, delimiter=";")
    obj = obj[obj['id'] != id]
    obj.to_csv(csvFile, index=False, sep=";", encoding="utf-8-sig")

    print("Student has been deleted")

while True:
    choice = input("1 - add a student/ 2 - show all students/ 3 - search by name/ 4 - show high scoring users/ 5 - get average grade/ 6 - delete student/ anything else - exit\n")

    if choice == "1":
        name = input("Student's name: ")
        age = int(input("Student's age: "))
        grade = int(input("Student's grade (1-5): "))
        addStudent("data/studentsNew.csv", name, age, grade)
    elif choice == "2":
        showAllStudents("data/studentsNew.csv")
    elif choice == "3":
        name = input("Student's name: ")
        searchStudentByName("data/studentsNew.csv", name)
    elif choice == "4":
        showHighScoringStudents("data/studentsNew.csv")
    elif choice == "5":
        getAverageGrade("data/studentsNew.csv")
    elif choice == "6":
        id = int(input("Student's id: "))
        deleteStudent("data/studentsNew.csv", id)
    else:
        break