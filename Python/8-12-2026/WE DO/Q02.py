number =int(input("Enter the Number: "))
if(number>0 and number<10):
    for i in range(number,0,-1):
            for j in range(1,10):       
                if(j<=(number-i)):
                    print(" ",end='')
                elif(j>=number+i):
                    print(" ",end='')
                else:
                   print("*",end='')
            print(end="\n")
