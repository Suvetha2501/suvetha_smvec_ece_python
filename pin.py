pin = input("Enter the four digit pin: ")

if len(pin) == 4:
    print("It is valid")
    if pin == "1234":
        print("Access granted")
    else:
        print("Incorrect pin")
else:
    print("Invalid pin format")
