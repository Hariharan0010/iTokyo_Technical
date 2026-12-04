#Valid Triangle Check
#Program Begins

side1 = int(input("Side 1 = "))
side2 = int(input("Side 2 = "))
side3 = int(input("Side 3 = "))

if(side1+side2>side3 and side2+side3>side1 and side1+side3>side2):
    print("Valid Triangle")
else:
    print("Not a Valid Triangle")

#Program ends