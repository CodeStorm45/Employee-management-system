word_inp = input("Enter the string: ")

new_str = word_inp.split()

frequency = {}

for word in new_str:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print(frequency)
