import math

print("======================================")
print("     ENGINEERING CALCULATION TOOL     ")
print("======================================")

value = float(input("Enter a numerical value: "))
exponent = float(input("Enter an exponent: "))
decimal_val = float(input("Enter a decimal measurement: "))

power_val = math.pow(value, exponent)
sqrt_val = math.sqrt(value)
ceil_val = math.ceil(decimal_val)
floor_val = math.floor(decimal_val)

print("\n--- Results ---")
print(f"Value               : {value}")
print(f"Exponent            : {exponent}")
print(f"Power (pow)         : {power_val}")
print(f"Square Root (sqrt)  : {sqrt_val:.4f}")
print(f"Decimal Value       : {decimal_val}")
print(f"Ceil Value          : {ceil_val}")
print(f"Floor Value         : {floor_val}")
print("======================================")