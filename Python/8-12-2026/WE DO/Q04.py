number =int(input("Enter the Number: "))
if(number>0 and number<10):
    for i in range(1,number+1):
            for j in range(1,10):       
                if(j<=(number-i)):
                    print(" ",end='')
                elif(j>=number+i):
                    print(" ",end='')
                elif(i!=number):
                    if(j==(number-i)+1 ):
                        print("*",end='')
                    elif(j==(number+i)-1 ):
                        print("*",end='')
                    else:
                         print(" ",end='')
                else:
                     print("*",end='')
            print(end="\n")
