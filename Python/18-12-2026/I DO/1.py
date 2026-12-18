l=[1,2,3,4,5]

try:
    a=int(input("Enter the First number: "))
    b=int(input("Enter the Second number: "))
    result=a/b
    print(l[92])
except ZeroDivisionError:
    print("You have entred a second number as 0.Cannot divide by zero.")
except IndexError:
    print("The index to access the element is out of range.")
except ValueError:
    print("Enter the correct value.")
else:
    print("No Execption Encountred")
finally:
    print("Executed During the execption and not during the execution.")