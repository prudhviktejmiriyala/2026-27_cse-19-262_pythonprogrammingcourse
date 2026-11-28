students = {
    "S101": {
        "name": "Krishna",
        "marks": 85
    },
    "S102": {
        "name": "Ravi",
        "marks": 90
    },
    "S103": {
        "name": "Priya",
        "marks": 88
    }
}

print("Student Details:\n")

for student_id, details in students.items():
    print("Student ID:", student_id)
    print("Name:", details["name"])
    print("Marks:", details["marks"])
    print()