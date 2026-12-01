username = "student"
password = "python123"
entered_username = input("Enter username:")
entered_password = input("ENter password:")
username_correct = entered_username == username
password_correct = entered_password == password
login_success = username_correct and password_correct
print("Username correct:",username_correct)
print("Password correct:",password_correct)
print("Login successfull:",login_success)
