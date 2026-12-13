choice = int(input())

if choice < 1 or choice > 5:
    print("Invalid choice")
else:
    a = int(input("Enter 1st number: "))
    b = int(input("Enter 2nd number: "))

    if choice == 1:
        print(a + b)

    elif choice == 2:
        print(a - b)

    elif choice == 3:
        print(a * b)

    elif choice == 4:
        if b == 0:
            print("Division by zero")
        else:
            print(a / b)

    elif choice == 5:
        if b == 0:
            print("Division by zero")
        else:
            print(a % b)