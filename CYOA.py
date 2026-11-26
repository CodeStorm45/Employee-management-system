name = input("Enter your name: ")
print(f" Hello, {name}!,Welcome to choose your own adventure game! In this game, you will make choices that will determine the outcome of the story. Good luck!")

prompt = input("You find yourself in a dark forest. There are two paths in front of you. Do you want to go left or right? (Type 'left' or 'right'): ")

if prompt == "left":
    choice = input("You walk down the left path and encounter a wild bear! Do you want to run or fight? (Type 'run' or 'fight'): ")

    if choice == "run":

        choice = input("You run away from the bear and find a hidden treasure chest! You open it and find gold and jewels. but you need a key to open it (Search or break it)!")

        if choice == "search":
            print("You search the area and find a key hidden under a rock. You use the key to open the treasure chest and find even more gold and jewels! You win!")

        elif choice == "break":
            print("You try to break the treasure chest open, but it is too strong. The bear catches up to you and you are forced to run away empty-handed. You lose!")

        else:
            print("Invalid choice. Please type 'search' or 'break'.")

    elif choice == "fight":
        print("You try to fight the bear, but it is too strong. You are injured and forced to run away. You lose!")

    else:
        print("Invalid choice. Please type 'run' or 'fight'.")

elif prompt == "right":
    choice = input("You walk down the right path and encounter a mysterious old man. He offers you a choice between two potions. Do you want to take the red potion or the blue potion? (Type 'red' or 'blue'): ")

    if choice == "red":
        print("You take the red potion and suddenly feel a surge of energy! You are able to defeat the old man and claim his treasure. You win!")
    elif choice == "blue":
        print("You take the blue potion and suddenly feel very sleepy. You fall asleep and wake up to find that the old man has stolen all your belongings. You lose!")

    else:
        print("Invalid choice. Please type 'red' or 'blue'.")


print("Thank you for playing the game, " + name + "! We hope you enjoyed your adventure.")
    

   
