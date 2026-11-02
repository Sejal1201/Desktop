print("===========================================")
print("       CALENDAR VERIFICATION SYSTEM")
print("===========================================")

year = int(input("Enter year: "))

if year <= 0:
    print("Invalid year")
else:
    print()
    print("------------------------------------------")
    print("Year:", year)

    if year % 400 == 0:
        print("Status: LEAP YEAR")
        print("Days in Year: 366 days")
        print("Days in February: 29 days")
        print("Reason: Century year divisible by 400")

    elif year % 100 == 0:
        print("Status: COMMON YEAR")
        print("Days in Year: 365 days")
        print("Days in February: 28 days")
        print("Reason: Century year not divisible by 400")

    elif year % 4 == 0:
        print("Status: LEAP YEAR")
        print("Days in Year: 366 days")
        print("Days in February: 29 days")
        print("Reason: Divisible by 4 and not a century year")

    else:
        print("Status: COMMON YEAR")
        print("Days in Year: 365 days")
        print("Days in February: 28 days")
        print("Reason: Not divisible by 4")

    print("=============================================")