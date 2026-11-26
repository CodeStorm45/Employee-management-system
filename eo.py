numbers = input("Enter the numbers: ")
new_numbers = numbers.split()
numbers = [int(x) for x in new_numbers]

even_num = []
odd_num = []

for num in numbers:
    if (num % 2) == 0:
        even_num.append(num)
    if (num % 2) != 0:
        odd_num.append(num)

print(f"The even numbers are: {even_num}")
print(f"The odd numbers are : {odd_num}") 