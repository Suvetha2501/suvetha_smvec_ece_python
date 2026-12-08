n = int(input("Employees: "))

for i in range(1, n + 1):
    total = 0
    for d in range(5):
        total += int(input("Hours: "))
    print("Employee", i, "Total =", total)
