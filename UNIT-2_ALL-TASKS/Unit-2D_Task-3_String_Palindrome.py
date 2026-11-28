text = input("Enter a string: ")

processed_text = text.replace(" ", "").lower()

if processed_text == processed_text[::-1]:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")
