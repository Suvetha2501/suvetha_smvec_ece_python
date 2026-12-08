h = input("Enter category:")
match h:
    case "Acident":
        print("Critical")
    case "SevereBleeding":
        print("High Priority")
    case "Cancer":
        print("Normal")
    case "Fever":
        print("General")
    case _:
        print("Enter the category")
