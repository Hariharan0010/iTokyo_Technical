weight = int(input("Enter weight in kg: "))
fragile = int(input("Enter the Flag(1 for yes or 0 for no): "))

if weight > 20:
    print("Rejected")
else:
    if fragile == 1:
        print("Padded packaging")
    else:
        print("Standard packaging")