def number():
    int_input = input("Enter the integer: ")
    new_int = int_input.split()
    numbers = [int(x) for x in new_int]

    max_numbers = numbers[0]
    min_numbers = numbers[0]

    for num in numbers:
        if num > max_numbers:
            max_numbers = num
    
        if num < min_numbers:
            min_numbers = num

    print(f"the max value in the list is: {max_numbers}")
    print(f"the min value in the list is: {min_numbers}")

number()


    