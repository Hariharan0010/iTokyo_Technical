try:
    number=int(input("Enter the number: "))
    number2=int(input("Enter the Second number: "))
    print(f"{number} % {number2} = {number/number2}")
except ValueError:
    print("Please enter a valid number.")
except ZeroDivisionError:
    print("Cannot divide by Zero.")

