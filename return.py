s_username = "emc"
s_password = "emc123"

uname = input("Enter your username: ")
password  = input("Enter your password: ")

def validate (uname, password):
    if uname == s_username and password == s_password:
        print("True")
    else:
        print("False")

print(validate(uname, password))

