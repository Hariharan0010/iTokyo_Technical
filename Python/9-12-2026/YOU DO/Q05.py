operator = input("Enter operator: ")
if operator not in ['+', '-', '*', '/', '%']:
    print("Invalid operator")
else:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    if operator in ['/', '%'] and num2 == 0:
        print("Cannot divide by zero")
    else:
        if operator == '+':
            print(num1 + num2)
        elif operator == '-':
            print(num1 - num2)
        elif operator == '*':
            print(num1 * num2)
        elif operator == '/':
            print(num1 / num2)
        elif operator == '%':
            print(num1 % num2)