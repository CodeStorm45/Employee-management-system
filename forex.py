sum = 0

for i in range(10):
    user_input = input("Enter a number: ")
    sum = sum + int(user_input)

average = sum / 10

print("the sum of the user input is:", sum)
print("the average of the user input is:", average)