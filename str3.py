def palindrome():
    palindrome = ""
    char = input("Enter the string: ")
    for word in char:
        palindrome = word +  palindrome

    if char == palindrome:
        print("It is in palindrome")
    elif char != palindrome:
        print("It is not in palindrome") 
    else:
        print("Invalid input")


palindrome()

