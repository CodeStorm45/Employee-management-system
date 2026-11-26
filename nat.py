sum = 0

natural_numbers = int(input("Enter the number of natural numbers to sum: "))

for i in range(1, natural_numbers + 1):
    sum = sum + i

print("The sum of the first", natural_numbers, "natural numbers is:", sum)