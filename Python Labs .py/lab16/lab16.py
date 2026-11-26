def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None
    return a / b

def modulus(a, b):
    if b == 0:
        return None
    return a % b

def power(base, exp=2):
    return base ** exp

def format_number(n):
    if n is None:
        return "Undefined (Error)"
    return int(n) if n == int(n) else n

history = []

print("=======================================")
print("  ENTERPRISE MODULAR UTILITY CALCULATOR")
print("=======================================")

while True:
    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus / Remainder (%)")
    print("6. Power / Exponentiation (Default: Square)")
    print("7. View Calculation History")
    print("8. Exit")

    choice = input("\nEnter your choice (1-8): ")

    if choice in ['1', '2', '3', '4', '5']:
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            a_fmt = format_number(a)
            b_fmt = format_number(b)
            
            if choice == '1':
                res = add(a, b)
                op = '+'
            elif choice == '2':
                res = subtract(a, b)
                op = '-'
            elif choice == '3':
                res = multiply(a, b)
                op = '*'
            elif choice == '4':
                res = divide(a, b)
                op = '/'
            elif choice == '5':
                res = modulus(a, b)
                op = '%'
                
            res_fmt = format_number(res)
            calc_str = f"{a_fmt} {op} {b_fmt} = {res_fmt}"
            print(f"[RESULT] {calc_str}")
            history.append(calc_str)
            
        except ValueError:
            print("[ERROR] Please enter valid numbers.")

    elif choice == '6':
        try:
            base = float(input("Enter base number: "))
            exp_input = input("Enter exponent (Press Enter for default 2): ")
            
            if exp_input.strip() == "":
                res = power(base)
                exp_used = 2
            else:
                exp_used = float(exp_input)
                res = power(base, exp_used)
                
            base_fmt = format_number(base)
            exp_fmt = format_number(exp_used)
            res_fmt = format_number(res)
            
            calc_str = f"{base_fmt} ^ {exp_fmt} = {res_fmt}"
            print(f"[RESULT] {calc_str}")
            history.append(calc_str)
            
        except ValueError:
            print("[ERROR] Please enter valid numbers.")

    elif choice == '7':
        print("\n--- Calculation History ---")
        if not history:
            print("History is empty.")
        else:
            for i, record in enumerate(history, 1):
                print(f"{i}. {record}")

    elif choice == '8':
        print("Exiting calculator. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice. Please enter a number from 1 to 8.")