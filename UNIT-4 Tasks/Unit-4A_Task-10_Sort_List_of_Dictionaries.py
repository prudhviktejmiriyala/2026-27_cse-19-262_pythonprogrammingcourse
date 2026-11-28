students = [
    {"name": "Krishna", "marks": 85},
    {"name": "Ravi", "marks": 92},
    {"name": "Priya", "marks": 78},
    {"name": "Anu", "marks": 88}
]

print("Original List:")
for student in students:
    print(student)

ascending = sorted(students, key=lambda x: x["marks"])

descending = sorted(students, key=lambda x: x["marks"], reverse=True)

print("\nStudents Sorted by Marks (Ascending):")
for student in ascending:
    print(student)

print("\nStudents Sorted by Marks (Descending):")
for student in descending:
    print(student)