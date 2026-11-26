import csv
import os

def read_all_students(filename):
    if not os.path.exists(filename):
        print(f"[ERROR] '{filename}' not found.")
        return
        
    print("\n---------------- ALL ENROLLED STUDENTS ----------------")
    print(f"{'Roll No':<8} {'Name':<10} {'Subject':<10} {'Marks'}")
    print("-" * 55)
    
    count = 0
    with open(filename, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(f"{row['RollNo']:<8} {row['Name']:<10} {row['Subject']:<10} {row['Marks']}")
            count += 1
            
    print("-" * 55)
    print(f"Total Records: {count}")

def filter_students_above_threshold(filename, threshold=50):
    if not os.path.exists(filename):
        print(f"[ERROR] '{filename}' not found.")
        return
        
    print(f"\n---------------- STUDENTS WITH MARKS > {threshold} ----------------")
    print(f"{'Roll No':<8} {'Name':<10} {'Subject':<10} {'Marks'}")
    print("-" * 55)
    
    count = 0
    with open(filename, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if int(row['Marks']) > threshold:
                print(f"{row['RollNo']:<8} {row['Name']:<10} {row['Subject']:<10} {row['Marks']}")
                count += 1
                
    print("-" * 55)
    print(f"Qualified Students Count: {count}")

print("=======================================")
print("    STUDENT RESULT ANALYSIS SYSTEM     ")
print("=======================================")

filename = "students_data.csv"
# Pre-populate CSV
with open(filename, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['RollNo', 'Name', 'Subject', 'Marks'])
    writer.writerows([
        ['101', 'Aman', 'Python', '85'],
        ['102', 'Riya', 'Python', '92'],
        ['103', 'Karan', 'Python', '45'],
        ['104', 'Neha', 'Python', '78'],
        ['105', 'Rohit', 'Python', '38'],
        ['106', 'Pooja', 'Python', '62']
    ])

while True:
    print("\nSelect an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")
    
    choice = input("\nEnter choice (1-3): ")
    
    if choice == '1':
        read_all_students(filename)
    elif choice == '2':
        filter_students_above_threshold(filename, 50)
    elif choice == '3':
        print("Thank you for using Student Result Analysis System. Goodbye!")
        break
    else:
        print("[ERROR] Invalid choice.")
        