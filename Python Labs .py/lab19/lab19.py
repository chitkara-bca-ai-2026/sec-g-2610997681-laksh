import os

def write_notes(filename, content):
    with open(filename, 'w') as file:
        file.write(content)
    print(f"[SUCCESS] Notes successfully saved to '{filename}'.")

def read_notes(filename):
    if os.path.exists(filename):
        with open(filename, 'r') as file:
            print(f"\n--- Notes Content ({filename}) ---")
            print(file.read())
    else:
        print(f"[ERROR] The file '{filename}' does not exist yet.")

print("=======================================")
print("    STUDENT NOTES MANAGEMENT SYSTEM    ")
print("=======================================")

filename = "notes.txt"

while True:
    print("\nSelect an operation:")
    print("1. Write / Save Notes")
    print("2. View Saved Notes")
    print("3. Exit")
    
    choice = input("\nEnter choice (1-3): ")
    
    if choice == '1':
        content = input("Enter notes to save:\n")
        write_notes(filename, content)
    elif choice == '2':
        read_notes(filename)
    elif choice == '3':
        print("Thank you for using the Notes Management System. Goodbye!")
        break
    else:
        print("[ERROR] Invalid choice. Please select 1-3.")