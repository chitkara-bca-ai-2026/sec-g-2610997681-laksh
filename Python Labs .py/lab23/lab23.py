import os

def store_student(filename, name, marks):
    with open(filename, 'a') as file:
        file.write(f"{name},{marks}\n")
    print(f"[SUCCESS] Record for '{name}' ({marks} marks) stored successfully.")

def display_and_calculate_average(filename):
    if not os.path.exists(filename):
        print(f"[ERROR] '{filename}' not found.")
        return
        
    total_marks = 0
    count = 0
    
    print("\n---------------- STUDENT MARKS LEDGER ----------------")
    print(f"{'No.':<4} {'Student Name':<15} {'Marks Obtained'}")
    print("-" * 54)
    
    with open(filename, 'r') as file:
        for i, line in enumerate(file, 1):
            name, marks = line.strip().split(',')
            marks = int(marks)
            total_marks += marks
            count += 1
            print(f"{i:<4} {name:<15} {marks}")
            
    print("-" * 54)
    if count > 0:
        avg = total_marks / count
        print(f"Total Students : {count}")
        print(f"Total Marks    : {total_marks}")
        print(f"Class Average  : {avg:.2f}")
    else:
        print("No records found.")
    print("-" * 54)

print("=======================================")
print("      STUDENT MARKS FILE HANDLING      ")
print("=======================================")

filename = "student_marks.txt"
# Pre-populate sample records
with open(filename, 'w') as f:
    f.write("Aman,85\nRiya,92\nKaran,78\n")

while True:
    print("\nSelect an operation:")
    print("1. Add & Store Student Marks")
    print("2. Display Records & Class Average")
    print("3. Exit")
    
    choice = input("\nEnter choice (1-3): ")
    
    if choice == '1':
        name = input("Enter Student Name: ")
        try:
            marks = int(input("Enter Marks (0-100): "))
            if 0 <= marks <= 100:
                store_student(filename, name, marks)
            else:
                print("[ERROR] Marks must be between 0 and 100.")
        except ValueError:
            print("[ERROR] Invalid marks input.")
    elif choice == '2':
        display_and_calculate_average(filename)
    elif choice == '3':
        print("Thank you for using Student Marks Tool. Goodbye!")
        break
    else:
        print("[ERROR] Invalid choice.")