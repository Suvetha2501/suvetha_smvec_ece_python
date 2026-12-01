student_mark = int(input("Enter mark:"))
student_medal = int(input("Medal obtained:"))
marks = 90
medal = 1
college = student_mark == marks
admission = student_medal == medal
free_seat = college or admission
print("Marks valid:",college)
print("Medal valid:",admission)
print("Obtained seat:",free_seat)
