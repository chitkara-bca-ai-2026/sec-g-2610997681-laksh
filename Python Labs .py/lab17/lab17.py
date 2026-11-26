students = {
    "101": {"Name": "Aman", "Marks": [85, 90, 78]},
    "102": {"Name": "Riya", "Marks": [92, 88, 95]},
    "103": {"Name": "Karan", "Marks": [74, 80, 82]}
}

def calculate_results(marks):
    total = sum(marks)
    average = total / len(marks)
    return total, average

def display_student(roll, student_dict):
    marks = student_dict["Marks"]
    total, average = calculate_results(marks)
    name = student_dict["Name"]
    print(f"Roll No: {roll:<3} | Name: {name:<5} | Marks: {marks} | Total: {total} | Average: {average:.2f}%")

def add_student(records_dict, roll, name, marks):
    if roll in records_dict:
        print(f"[ERROR] Student with Roll Number '{roll}' already exists.")
    else:
        records_dict[roll] = {"Name": name, "Marks": marks}
        print(f"[SUCCESS] Student '{name}' (Roll No: {roll}) added successfully.")

print("=======================================")
print("      STUDENT RECORDS MANAGEMENT SYSTEM")
print("=======================================")

while True:
    print("\nSelect an operation:")
    print("1. Display All Students")
    print("2. Add New Student")
    print("3. Search Student")
    print("4. Exit")
    
    choice = input("\nEnter choice (1-4): ")
    
    if choice == '1':
        print("\n--- All Student Records ---")
        for roll, details in students.items():
            display_student(roll, details)
        print(f"Total Students: {len(students)}")
            
    elif choice == '2':
        print("\n--- Add New Student ---")
        roll = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")
        print("Enter marks for 3 subjects:")
        try:
            m1 = int(input("Subject 1: "))
            m2 = int(input("Subject 2: "))
            m3 = int(input("Subject 3: "))
            add_student(students, roll, name, [m1, m2, m3])
        except ValueError:
            print("[ERROR] Marks must be integers.")
            
    elif choice == '3':
        roll = input("Enter Roll Number to search: ")
        student = students.get(roll)
        if student:
            print("[RECORD FOUND]")
            display_student(roll, student)
        else:
            print(f"[ERROR] No student found with Roll Number '{roll}'.")
            
    elif choice == '4':
        print("Thank you for using the Student Records System. Goodbye!")
        break
        
    else:
        print("[ERROR] Invalid choice. Please select 1-4.")