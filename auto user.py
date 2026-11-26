import ast

print("------------Automated user access identifier --------------")

criteria = {

    "tester": [
        " Read application code",
        " Execute test cases",
        " Report bugs and defects"
    ],

    "developer": [
        " Create and modify source code ",
        " Commit and push code to Git repository",
        " Deploy code to the development environment"
    ],

    "devops engineer": [
        " Configure and manage infrastructure",
        " Automate deployment processes",
        " Monitor system performance and availability"
    ],
}

actions = {
    "1": "Register a new user",
    "2": "Check user permissions",
    "3": "Revoke user permissions"
}

for key, value in actions.items():
    print(f"{key}: {value}")

def reg_user():
        name = input("Enter your name: ")
        role = input("Enter the role: ").lower()
        if role == "tester":
            with open ("users.txt", "a") as f:
                f.write("Name: " + name  + ", " + " Role: " + role  + ", " + "Permissions: " + ", ".join(criteria["tester"]) + "\n")
        elif role == "developer":
            with open ("users.txt", "a") as f:
                f.write("Name: " + name + ", " + " Role: " + role + ", " + "Permissions: " + ", ".join(criteria["developer"]) + "\n")
        elif role == "devops engineer":
            with open ("users.txt", "a") as f:
                f.write("Name: " + name + ", " + " Role: " + role + ", " + "Permissions: " + ", ".join(criteria["devops engineer"]) + "\n")
  
        else:
            print("Invalid role. Please enter a valid role.")

def check_permissions():
    user = input("Enter the name of the user to view permission: ")


    with open ("users.txt", "r") as f:
        users = ast.literal_eval(f.read())
        print(users)

    if user in users:
        for permission in users[user]["permissions"]:
            print(permission)
    else:
        print("No user exist")


user_input = input("Which are the actions you want to perform: 1/2/3: ")

if user_input == "1":
    reg_user()
elif user_input == "2":
    check_permissions()
else:
    print("enter a valid input") 