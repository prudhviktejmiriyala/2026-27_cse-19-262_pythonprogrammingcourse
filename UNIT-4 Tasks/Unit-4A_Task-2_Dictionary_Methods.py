student = {
    "name": "Krishna",
    "age": 20,
    "course": "Python"
}

print("Original Dictionary:")
print(student)

# keys()
print("\nKeys:")
print(student.keys())

# values()
print("\nValues:")
print(student.values())

# items()
print("\nItems:")
print(student.items())

# get()
print("\nUsing get() to access 'name':")
print(student.get("name"))

# update()
print("\nUsing update() to add city and update age:")
student.update({"city": "Guntur", "age": 21})
print(student)

# pop()
print("\nUsing pop() to remove 'course':")
removed_value = student.pop("course")
print("Removed Value:", removed_value)

print("\nFinal Dictionary:")
print(student)