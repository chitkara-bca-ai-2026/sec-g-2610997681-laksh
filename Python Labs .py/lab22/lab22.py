import os

def search_keyword(filename, keyword):
    if not os.path.exists(filename):
        print(f"[ERROR] '{filename}' not found.")
        return
    
    count = 0
    print(f"\n--- Search Results for '{keyword}' ---")
    with open(filename, 'r') as file:
        for line_num, line in enumerate(file, 1):
            if keyword.lower() in line.lower():
                print(f"Line {line_num} (1 match): {line.strip()}")
                count += line.lower().count(keyword.lower())
    
    print(f"\n[FOUND] Total occurrences of '{keyword}': {count}")

def display_document(filename):
    if not os.path.exists(filename):
        print(f"[ERROR] '{filename}' not found.")
        return
    with open(filename, 'r') as file:
        print(f"\n--- Full Report Document ({filename}) ---")
        for line_num, line in enumerate(file, 1):
            print(f"{line_num} | {line.strip()}")

print("=======================================")
print("        KEYWORD SEARCH UTILITY         ")
print("=======================================")

filename = "report.txt"
# Pre-populating file for testing
with open(filename, 'w') as f:
    f.write("Annual Technology and AI Progress Report.\n")
    f.write("The adoption of Artificial Intelligence accelerated across business units.\n")
    f.write("AI algorithms improved diagnostic accuracy in healthcare operations.\n")
    f.write("Data engineering pipelines were upgraded to support real-time data streaming.\n")
    f.write("The company plans further investments in AI research and machine learning.\n")

while True:
    print("\nSelect an operation:")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")
    
    choice = input("\nEnter choice (1-3): ")
    
    if choice == '1':
        word = input("Enter keyword to search: ")
        search_keyword(filename, word)
    elif choice == '2':
        display_document(filename)
    elif choice == '3':
        print("Thank you for using Keyword Search Utility. Goodbye!")
        break
    else:
        print("[ERROR] Invalid choice.")