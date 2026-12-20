username = "admin"
password = "admin123"

print("===== LOGIN SYSTEM =====")

entered_username = input("Enter username: ")
entered_password = input("Enter password: ")

if entered_username == username and entered_password == password:
    print("Login Successful!")
else:
    print("Invalid Username or Password")