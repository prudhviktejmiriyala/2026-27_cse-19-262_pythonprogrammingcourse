squares = {num: num ** 2 for num in range(1, 11)}

print("Number : Square")
for number, square in squares.items():
    print(number, ":", square)