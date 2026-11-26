def second_largest():
    user_inp = input("Enter the numbers: ").split()
    numbers = [int(x) for x in user_inp]

    first_largest = numbers[0]
    second_largest = numbers[0]

    for num in numbers:
        if num > first_largest:
            second_largest = first_largest
            first_largest = num
        if num < second_largest and num != first_largest:
            second_largest = num

    print(f"The first largest number from the list of integers is: {first_largest}")
    print(f"The second largest number from the list of integers is: {second_largest}")


second_largest()
