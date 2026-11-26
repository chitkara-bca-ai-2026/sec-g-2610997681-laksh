import os

def get_document_statistics(filename):
    if not os.path.exists(filename):
        return 0, 0, 0
    with open(filename, 'r') as file:
        content = file.read()
        char_count = len(content)
        words = content.split()
        word_count = len(words)
        
    with open(filename, 'r') as file:
        lines = file.readlines()
        line_count = len(lines)
        
    return line_count, word_count, char_count

def display_document(filename):
    if not os.path.exists(filename):
        print(f"[ERROR] '{filename}' does not exist.")
        return
    with open(filename, 'r') as file:
        print(f"\n--- Document Preview ({filename}) ---")
        for i, line in enumerate(file, 1):
            print(f"{i} | {line.strip()}")

print("=======================================")
print("      DOCUMENT STATISTICS ANALYZER     ")
print("=======================================")

filename = "document.txt"
# Pre-populating file for testing
with open(filename, 'w') as f:
    f.write("Artificial Intelligence is transforming modern industries.\n")
    f.write("Python provides powerful libraries for text processing and data analysis.\n")
    f.write("Developers use file handling to store and retrieve persistent records.\n")
    f.write("Modular programming ensures code is clean, reusable, and easy to maintain.\n")

while True:
    print("\nSelect an operation:")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")
    
    choice = input("\nEnter choice (1-3): ")
    
    if choice == '1':
        lines, words, chars = get_document_statistics(filename)
        print("\n---------------- DOCUMENT REPORT ----------------")
        print(f"Target File      : {filename}")
        print(f"Total Lines      : {lines}")
        print(f"Total Words      : {words}")
        print(f"Total Characters : {chars}")
        print("-------------------------------------------------")
    elif choice == '2':
        display_document(filename)
    elif choice == '3':
        print("Thank you for using Document Statistics Analyzer. Goodbye!")
        break
    else:
        print("[ERROR] Invalid choice. Please select 1-3.")