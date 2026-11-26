print("======================================")
print("     CALENDAR VERIFICATION SYSTEM     ")
print("======================================")

year = int(input("Enter year: "))

if year <= 0:
    print("Error: Please enter a positive integer greater than 0.")
else:
    is_leap = False
    reason = ""

    if year % 100 == 0:
        if year % 400 == 0:
            is_leap = True
            reason = "Century year divisible by 400"
        else:
            reason = "Century year not divisible by 400"
    else:
        if year % 4 == 0:
            is_leap = True
            reason = "Divisible by 4 and not a century year"
        else:
            reason = "Not divisible by 4"

    days_in_year = 366 if is_leap else 365
    days_in_feb = 29 if is_leap else 28
    status = "LEAP YEAR" if is_leap else "COMMON YEAR"

    print("--------------------------------------")
    print(f"Year: {year}")
    print(f"Status: {status}")
    print(f"Days in Year: {days_in_year} days")
    print(f"Days in February: {days_in_feb} days")
    print(f"Reason: {reason}")
    print("--------------------------------------")