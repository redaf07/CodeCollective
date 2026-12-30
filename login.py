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
    
elif choice == "4":
    old = input("Enter old password: ")

    if old == password:
        new = input("Enter new password: ")
        password = new
        print("Password Changed Successfully!")
    else:
        print("Incorrect Old Password!")

elif choice == "5":
    print("Thank you! Visit Again!")
elif choice == "1":
    attempts = 3

    while attempts > 0:
        user_password = input("Enter password: ")

        if user_password == password:
            print("Login Successful!")
            break
        else:
            attempts -= 1
            print("Wrong Password!")
            print("Attempts left:", attempts)

    if attempts == 0:
        print("Account temporarily locked!")
    print("Thank you! Exiting...")

else:
    print("Invalid Choice! Please select 1, 2 or 3.")
