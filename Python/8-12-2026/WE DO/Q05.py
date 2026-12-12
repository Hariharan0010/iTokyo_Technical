number = int(input("Enter the number: "))
if(number>0 and number<10):
    for i in range(1,number+1):
        for j in range(1,number * 2):
            if(j<=number-i):
                print(" ",end='')
            elif(j>=number+i):
                print(" ",end='')
            else:
                print("*",end='')
        print(end='\n')
    for i in range(number-1,0,-1):
        for j in range(1,number * 2):
            if(j<=number-i):
                print(" ",end='')
            elif(j>=number+i):
                print(" ",end='')
            else:
                print("*",end='')
        print(end='\n')