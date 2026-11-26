import random

print("Welcome to the number guessing game")

number = random.randint(1, 100)
attempt = 0

while True:


    guess = int(input("Guess a number between 1 and 100: "))
    attempt += 1

    if guess < number:
        print("Too low! Try again.")
    elif guess > number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You've guessed the correct number:", number)
        print("You guessed the number in", attempt, "attempts.")
        break


