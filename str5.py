def large_word():
    char = input("Enter the string: ")
    words = char.split()
    longest_word = ""

    for word in words:
        if len(word) > len(longest_word):
            longest_word = word

    print("Longest word: ", longest_word)
    print("Length:", len(longest_word))

large_word()    
