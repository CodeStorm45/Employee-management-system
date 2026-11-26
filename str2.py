char = input("Enter the string: ").lower()

vowels = "aeiouAEIOU"
consonants = "bcdfghjklmnpqrstvwxyz"

vowel_count = 0
consonants_count = 0

for word in char:
    if word in vowels:
        vowel_count += 1
    elif word in consonants:
        consonants_count += 1

print("Number of vowels in the string: ", vowel_count)
print("Number of consonants in the string: ", consonants_count)