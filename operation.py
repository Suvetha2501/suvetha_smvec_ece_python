p = float(input("Enter the price: "))
q = int(input("Enter the quantity: "))
d = float(input("Enter the discount percentage: "))

t = p * q
discount = t * (d / 100)
total = t - discount

print("Total after discount:", total)
