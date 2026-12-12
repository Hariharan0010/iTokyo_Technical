number=int(input("Enter the number: "))
for i in range(1,number+1):
    num=1
    for j in range(1,number+1):
        if(j<=number-i):
            print(" ",end='')
        elif(j>number-i):
            print(num,end='')
            num=num+1
    print(end='\n')