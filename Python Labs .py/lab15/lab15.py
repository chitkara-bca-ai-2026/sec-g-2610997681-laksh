students = {
    "101": {"Name": "Aman", "Branch": "BCA AI", "Semester": "1", "Marks": [85, 90, 78]},
    "102": {"Name": "Riya", "Branch": "BCA AI", "Semester": "1", "Marks": [92, 88, 95]},
    "103": {"Name": "Karan", "Branch": "BCA AI", "Semester": "1", "Marks": [74, 80, 82]}
}

print("=======================================")
print("  STUDENT INFORMATION MANAGEMENT SYSTEM")
print("=======================================")

while True:
    print("\nSelect an operation:")
    print("1. View All Students")
    print("2. Search Student by Roll Number")
    print("3. Register New Student")
    print("4. Update Student Details")
    print("5. View Academic Performance")
    print("6. Delete Student Record")
    print("7. Exit")
    
    choice = input("\nEnter your choice (1-7): ")
    
    if choice == '1':
        print("\n--- Enrolled Student Records ---")
        for roll, details in students.items():
            print(f"Roll No: {roll:<4} | Name: {details['Name']:<6} | Branch: {details['Branch']}")
            print(f"| Sem: {details['Semester']} | Marks: {details['Marks']}")
        print(f"Total Enrolled Students: {len(students)}")
        
    elif choice == '2':
        roll_num = input("Enter Roll Number to search: ")
        student = students.get(roll_num)
        if student:
            print(f"\n[FOUND] Record for Roll No {roll_num}:")
            print(f"  Name      : {student['Name']}")
            print(f"  Branch    : {student['Branch']}")
            print(f"  Semester  : {student['Semester']}")
            print(f"  Marks     : {student['Marks']}")
        else:
            print(f"\n[ERROR] Roll No {roll_num} not found.")
            
    elif choice == '3':
        print("\n--- Register New Student ---")
        roll_num = input("Enter Roll Number: ")
        if roll_num in students:
            print(f"[ERROR] Roll No {roll_num} already exists.")
        else:
            name = input("Enter Student Name: ")
            branch = input("Enter Branch (e.g. BCA AI): ")
            sem = input("Enter Semester: ")
            print("Enter marks obtained in 3 subjects:")
            m1 = int(input("  Subject 1: "))
            m2 = int(input("  Subject 2: "))
            m3 = int(input("  Subject 3: "))
            
            students[roll_num] = {
                "Name": name,
                "Branch": branch,
                "Semester": sem,
                "Marks": [m1, m2, m3]
            }
            print(f"\n[SUCCESS] Student '{name}' (Roll No: {roll_num}) registered successfully.")
            
    elif choice == '4':
        roll_num = input("Enter Roll Number to update: ")
        student = students.get(roll_num)
        if student:
            print(f"Current details for {student['Name']} (Roll {roll_num}):")
            print(f"1. Branch: {student['Branch']} | 2. Semester: {student['Semester']}")
            field_choice = input("Choose field to update (1 for Branch, 2 for Semester): ")
            
            if field_choice == '1':
                new_branch = input("Enter new branch: ")
                student['Branch'] = new_branch
                print(f"[SUCCESS] Branch updated to '{new_branch}'.")
            elif field_choice == '2':
                new_sem = input("Enter new semester: ")
                student['Semester'] = new_sem
                print(f"[SUCCESS] Semester updated to '{new_sem}'.")
            else:
                print("[ERROR] Invalid field choice.")
        else:
            print(f"[ERROR] Roll No {roll_num} not found.")
            
    elif choice == '5':
        roll_num = input("Enter Roll Number for Academic Performance: ")
        student = students.get(roll_num)
        if student:
            marks = student['Marks']
            total = sum(marks)
            avg = total / len(marks)
            status = "PASS" if avg >= 40 else "FAIL"
            
            print("\n=============== ACADEMIC REPORT ===============")
            print(f"Student Name : {student['Name']} (Roll: {roll_num})")
            print(f"Subject Marks: {marks}")
            print(f"Total Marks  : {total} / 300")
            print(f"Average Marks: {avg:.2f}%")
            print(f"Final Result : {status}")
            print("===============================================")
        else:
            print(f"[ERROR] Roll No {roll_num} not found.")
            
    elif choice == '6':
        roll_num = input("Enter Roll Number to delete: ")
        removed_student = students.pop(roll_num, None)
        if removed_student:
            print(f"\n[SUCCESS] Record for '{removed_student['Name']}' (Roll No: {roll_num}) deleted successfully.")
        else:
            print(f"\n[ERROR] Roll No {roll_num} not found.")
            
    elif choice == '7':
        print("\nThank you for using Student Information System. Goodbye!")
        break
        
    else:
        print("\n[ERROR] Invalid choice. Please enter a number from 1 to 7.")