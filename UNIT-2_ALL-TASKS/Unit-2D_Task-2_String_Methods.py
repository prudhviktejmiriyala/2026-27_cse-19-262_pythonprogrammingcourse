text = "   Hello Python Programming   "

print("Original String:", text)

print("\nUsing upper():")
print(text.upper())

print("\nUsing lower():")
print(text.lower())

print("\nUsing strip():")
stripped_text = text.strip()
print(stripped_text)

print("\nUsing split():")
words = stripped_text.split()
print(words)
print("\nUsing join():")
joined_text = "-".join(words)
print(joined_text)
print("\nUsing replace():")

replaced_text = stripped_text.replace("Python", "Java")
print(replaced_text)
print("\nUsing find():")
position = stripped_text.find("Python")
print("'Python' found at index:", position)
