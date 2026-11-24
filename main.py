import csv

with open("data/students.csv", "w", newline="", encoding="utf-8-sig") as csvfile:
    writer = csv.writer(csvfile, delimiter=",")
    writer.writerow(["id","name","age","grade"])
    writer.writerow([1, "Alice", 20, "A"])
    writer.writerow([2, "Bob", 21, "B"])
    writer.writerow([3, "Charlie", 22, "C"])
    writer.writerow([4, "David", 23, "D"])
    writer.writerow([5, "Eve", 24, "E"])

print("CSV file 'students.csv' created successfully.")

with open("data/students.csv", "r", encoding="utf-8-sig") as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row)

with open("data/students.csv", "r", encoding="utf-8-sig") as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row[1])

with open("data/students.csv", "r", encoding="utf-8-sig") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        print(row["name"])


'''filltered_list = []

with open("data/students.csv", "r", encoding="utf-8-sig") as csvfile:
    reader = csv.reader(csvfile)

with open("data/students.csv", "r", encoding="utf-8-sig") as csvfile:
    filenames = ["id", "name", "age", "grade"]
    writer = csv.DictWriter(csvfile, fieldnames=["id", "name", "age", "grade"], delimiter=",")
    writer.writeheader()
    writer.writerows(filtered_list)'''