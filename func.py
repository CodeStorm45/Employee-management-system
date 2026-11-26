user_input = int(input("Enter your input: "))

def check_even_odd(user_input):
    if user_input % 2 == 0:
        print("The number is even.")
    else:
        print("The number is odd.")

check_even_odd(user_input)