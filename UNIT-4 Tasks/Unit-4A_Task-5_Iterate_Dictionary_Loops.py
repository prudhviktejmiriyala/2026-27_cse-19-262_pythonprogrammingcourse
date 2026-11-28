marks = {
    "Maths": 95,
    "Science": 88,
    "English": 92,
    "Computer": 98
}

print("Subjects:")
for key in marks.keys():
    print(key)

print("\nMarks:")
for value in marks.values():
    print(value)

print("\nSubject and Marks:")
for key, value in marks.items():
    print(key, ":", value)