def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

print("=======================================")
print("       MATHEMATICS LEARNING TOOL       ")
print("=======================================")

while True:
    print("\nSelect an operation:")
    print("1. Calculate Factorial")
    print("2. Generate Fibonacci Series")
    print("3. Exit")
    
    choice = input("\nEnter choice (1-3): ")
    
    if choice == '1':
        try:
            n = int(input("Enter a non-negative integer: "))
            if n < 0:
                print("[ERROR] Please enter a non-negative number.")
            else:
                result = factorial(n)
                print(f"[RESULT] Factorial of {n} ({n}!) = {result}")
        except ValueError:
            print("[ERROR] Invalid input. Must be an integer.")
            
    elif choice == '2':
        try:
            terms = int(input("Enter number of terms to generate: "))
            if terms < 0:
                print("[ERROR] Please enter a positive number of terms.")
            else:
                series = [fibonacci(i) for i in range(terms)]
                print(f"[RESULT] Fibonacci series ({terms} terms): {series}")
        except ValueError:
            print("[ERROR] Invalid input. Must be an integer.")
            
    elif choice == '3':
        print("Thank you for using the Mathematics Learning Tool. Goodbye!")
        break
        
    else:
        print("[ERROR] Invalid choice. Please select 1-3.")
        