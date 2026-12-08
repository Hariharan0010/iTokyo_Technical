#Print the first N natural numbers

number=int(input("Enter the Last Number: "))
for i in range(1,number+1):
    if(i!=number):
        print(i,end=",")
    else:
        print(i,end="")