try:
    a= int(input("Enter the number between 1 to 10: "))
    if(0<=a<=10):
        print("The Entred number is: ",a)
    else:
        raise TypeError("The Entered is not between 0 to 10.")

except ValueError:
    print("Please enter the correct input.")
except TypeError:
    print("The Entered is not between 0 to 10.")