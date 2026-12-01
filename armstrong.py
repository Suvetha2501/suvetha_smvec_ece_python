n=int(input("Enter the number:"))
p = n
sum = 0
while(n>0):
    d = n%10
    sum = sum+d*d*d
    n=n//10
if(p==sum):
      print("Armstrong No")
else:
    print("Not armstrong")
    


