op = input("Enter the Operator: ").strip()

if op not in ('+', '-', '*', '/', '%'):
    print("Invalid operator")
else:
    a = int(input("Enter the 1st number: "))
    b = int(input("Enter the 2nd number: "))
    
    if op in ('/', '%') and (b == 0 ):
        print("Cannot divide by zero ")
    elif op == '+':
        print(a + b)
    elif op == '-':
        print(a - b)
    elif op == '*':
        print(a * b)
    elif op == '/':
        print(a / b)
    elif op == '%':
        print(a % b)
