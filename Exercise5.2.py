numbers = []

while True:
    num = input("Enter a number (or press Enter to quit): ")
    if not num:
        break
    numbers.append(int(num))

# Print the five greatest numbers in descending order
print("The five greatest numbers are:", sorted(numbers, reverse=True)[:5])
