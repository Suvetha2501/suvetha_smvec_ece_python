math = int(input("Enter mark"))
science = int(input("Enter mark"))
avg = (math + science)/2
print(("NOT","YES")[math >= 80 and science >=80 and avg >= 85])
