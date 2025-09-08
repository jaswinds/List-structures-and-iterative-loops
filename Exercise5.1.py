import random

# Ask the user how many dice to roll
num_dice = int(input("How many dice do you want to roll? "))

# Initialize total sum
total = 0

# Roll the dice
for i in range(num_dice):
    total += random.randint(1, 6)

# Show the result
print("The total sum of the dice is:", total)
