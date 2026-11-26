name = input("Enter Employee Name: ")
print("Data type:", type(name))

emp_id = int(input("Enter Employee ID: "))
print("Data type:", type(emp_id))

salary = float(input("Enter Salary: "))
print("Data type:", type(salary))

department = input("Enter Department: ")
print("Data type:", type(department))

active_input = input("Is the employee active? (yes/no): ").strip().lower()
is_active = True if active_input == 'yes' else False
print("Data type:", type(is_active))

print("\n--- Employee Details ---")
print(f"Name       : {name}")
print(f"ID         : {emp_id}")
print(f"Salary     : {salary}")
print(f"Department : {department}")
print(f"Active     : {is_active}")
