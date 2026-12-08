n = int(input("Enter number of houses (N): "))
m = int(input("Enter number of months (M): "))

for i in range(1, n + 1):
    total = 0
    for j in range(1, m + 1):
        total += float(input("Enter units: "))
    print(f"House {i} Total Consumption = {total} units")
