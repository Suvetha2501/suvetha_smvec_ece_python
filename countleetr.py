a = input()
letter = 0
space = 0
special = 0
digit = 0
for ch in a:
    if ch.isalpha():
        letter += 1
    elif ch.isdigit():
        digit += 1
    elif ch == " ":
        space += 1
    else:
        special += 1
print("Alphabets:", letter)
print("Digits:", digit)
print("Special Characters:", special)
print("Spaces:",space)
 
