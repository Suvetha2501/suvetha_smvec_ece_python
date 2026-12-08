n = int(input())
original = n
reverse = 0
while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n //= 10
    print(reverse)

if(original == reverse):
    print("pal")
else:
    print("Not")
    
    
