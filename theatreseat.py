r = int(input("Enter number of rows: "))
c = int(input("Enter seats per row: "))

seat_num = 1
print("\n--- SCREEN THIS WAY ---\n")

for i in range(r):
    for j in range(c):
        print(seat_num, end=" ")
        seat_num += 1
    print() 
