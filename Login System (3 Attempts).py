# Program 15: Simple login system
correct_username = "admin"
correct_password = "1234"

for i in range(3):
    user = input("Enter username: ")
    pwd = input("Enter password: ")
    if user == correct_username and pwd == correct_password:
        print("Login successful!")
        break
    else:
        print("Invalid credentials. Try again.")
else:
    print("Too many failed attempts. Access denied.")
