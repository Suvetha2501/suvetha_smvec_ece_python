ins = input("Enter screen name:")
match ins:
    case "home":
        print("Opening home screen")
    case "profile":
        print("Opening profile")
    case "Reels":
        print("Opening settings")
    case _:
        print("screen not found")
        
