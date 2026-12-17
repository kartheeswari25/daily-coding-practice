print("===== STUDENT MARKS CALCULATOR =====")
name = input("Enter student name: ")
mark1 = float(input("Enter mark for subject 1: "))
mark2 = float(input("Enter mark for subject 2: "))
mark3 = float(input("Enter mark for subject 3: "))
mark4 = float(input("Enter mark for subject 4: "))
mark5 = float(input("Enter mark for subject 5: "))
total= mark1 + mark2 + mark3 + mark4 + mark5
average = total / 5
print("\n===== RESULT =====")
print("Student Name:" , name)
print("Total Marks:" , total)
print("Average:", average)
if average >= 90:
  print("Grade: A")
elif average >= 75:
  print("Grade: B")
elif average >= 60:
  print("Grade: C")
elif average >= 40:
  print("Grade: D")
else:
  print("Grade: Fail")
