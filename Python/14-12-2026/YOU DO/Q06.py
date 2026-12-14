n=int(input("n =  "))
if(n<2):
    print("A prime number must be greater than 1.")

elif(n>1):
    count=1
    for i in range(2,n):
        if(n%i==0):
            count+=1
    if(count>2):
        print("Not a prime number.")
    else:
        print("Prime number.")
    