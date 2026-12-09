# #Centered Star Pyramid

number =int(input("Enter the Number: "))
if(number>0 and number<10):
    for i in range(1,10):
        for j in range(1,10):
            if(i>number):
                break
            else:
                if(j<(9//2)+i):
                    print(" ",end='')
                elif(j>9//2):
                    print(" ",end='')
                else:
                    print("*",end='')
        print(end="\n")
