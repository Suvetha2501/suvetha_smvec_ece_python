y = int(input("Enter the year:"))
print(("Not leap year","leap year")[(y%4 == 0 or y%400 == 0) and (y%100 !=100)])

