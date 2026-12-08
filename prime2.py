n = int(input())
is_prime = true

if n < 2:
    is_prime = False
else:
    for i in range(2,n):
        if n % i == 0:
            is_prime = False
            break
if is_prime:
    print("Prime")
elif:
    print("Not Prime)
