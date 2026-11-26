print("=========================================")
print("         SCHOOL RESULT PROCESSING        ")
print("=========================================")

student_name = input("Enter Student Name : ")
roll_number = input("Enter Roll Number  : ")

print("\n--- Enter Marks for 5 Subjects (0-100) ---")
total_marks = 0
failed_in_any = False

for i in range(1, 6):
    while True:
        marks = float(input(f"Enter marks for Subject {i}: "))
        if 0 <= marks <= 100:
            if marks < 40:
                failed_in_any = True
            total_marks += marks
            break
        else:
            print("Error: Marks must be between 0 and 100.")

percentage = (total_marks / 500) * 100

if failed_in_any:
    result = "FAIL"
    grade = "F"
    remarks = "Failed in one or more subjects"
else:
    result = "PASS"
    if percentage >= 90:
        grade, remarks = "A+", "Outstanding"
    elif percentage >= 80:
        grade, remarks = "A", "Excellent"
    elif percentage >= 70:
        grade, remarks = "B", "Very Good"
    elif percentage >= 60:
        grade, remarks = "C", "Good"
    elif percentage >= 50:
        grade, remarks = "D", "Satisfactory"
    else:
        grade, remarks = "E", "Pass"

print("\n=========================================")
print("           STUDENT REPORT CARD           ")
print("=========================================")
print(f"Student Name : {student_name}")
print(f"Roll Number  : {roll_number}")
print("-----------------------------------------")
print(f"Total Marks  : {total_marks} / 500.0")
print(f"Percentage   : {percentage:.2f}%")
print(f"Result       : {result}")
print(f"Grade        : {grade}")
print(f"Remarks      : {remarks}")
print("=========================================")