n=int(input("n = "))
if(n>=0 and n<=9):
    print("Harshad Number.")
else:
    temp=n
    add=0
    while temp>0:
        add=add+(temp%10)
        temp//=10
    if(n%add==0):
        print("Harshad Number.")
    else:
        print("Not  a Harshad Number.")