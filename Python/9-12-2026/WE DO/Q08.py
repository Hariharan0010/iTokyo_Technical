age=int(input("Enter the age: "))
flag=int(input("Enter the Badge flag(0 or 1): "))
if(flag==0):
    print("Badge required.")
else:
    if(age>=18):
        print("Access Granted")
    else:
        print("Age requirement is not met")