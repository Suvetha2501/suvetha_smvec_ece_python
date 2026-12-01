mark = int(input("Enter ur mark:"))
sports_input = input("Do you have a sports medal?(yes/no):")
sports_medal = sports_input.lower() == "yes"
high_mark = mark >= 90
eligible = sports_medal or high_mark
print("Eligible for mark:",high_mark)
print("Eligible for sports:",sports_medal)
print("Scholarship:",eligible)
