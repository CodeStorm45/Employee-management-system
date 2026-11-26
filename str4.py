def count_characters():
       char_count = {}
       char = input("Enter a string: ")
       for word in char:
            if word in char_count:
                char_count[word] += 1
            else:
                char_count[word] = 1
       print(char_count)


count_characters()
