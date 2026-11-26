dict = {
    "Auwais": 849794798939,
    "Ahamed": 564654564645,
    "Aatif": 5454545454545
}

def add():
    user_name  = input("Enter the name: ")
    user_ph = input("Enter the phone number: ")
    with open ("file.txt", "a") as f:
        f.write(f"{user_name}:{user_ph}\n")
        print("Contact created successfully")

def search():
    user_search = input("Enter the name of the person to search the contact: ")
    with open("file.txt","r") as f:
        for key, value in dict.items():
            if user_search == key:
                print(f"{key} : {value} is available")
            else:
                print("No contact found")

def view():
    print(dict)

options = input("press 1 to view all the saved contacts and press 2 to add and  press 3 to search it: ")

if options == "1":
    view()
elif options == "2":
    add()
elif options == "3":
    search()
else:
    print("Invalid options")
