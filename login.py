print("===LOGIN PAGE==")
username = input("Enter username:")
password = input("Enter password:")
if username == "admin" and password == "1234":
    print("Login Successful!")
else:
    print("Invalid Username or Password")
    
print("===== LOGIN PAGE =====")
print("1. Login")
print("2. Password Recovery")
print("3. Exit")

choice = input("Enter your choice: ")

password = "1234"

if choice == "1":
    user_password = input("Enter password: ")

    if user_password == password:
        print("Login Successful!")
    else:
        print("Invalid Password!")

elif choice == "2":
    print("Password Recovery")
    print("Your password is:", password)

elif choice == "3":
    print("Thank you! Exiting...")

else:
    print("Invalid Choice! Please select 1, 2 or 3.")
