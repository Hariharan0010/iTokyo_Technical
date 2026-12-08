# Current Progress:  
#        Divide the box into three vertical panels

print("70+12+14+4 = 100 columns\n")
rows = 30
columns =100
for height in range(1,3+1):
    for width in range(1,columns+1):
        if(height==1 or height==3):
            if(width==1 or width==columns):
                print("+",end='')
            else:
                print("-",end='')
        elif(width==1 or width==(columns-16) or width == columns-34 or width==columns-26 or width==columns-20):
            print("|",end='')
        elif(width==2):
            print("Board",end='')
        elif(width==67):
            print("Jumps",end='')
        elif(width==75):
                    print("Game info",end='')
        else:
            print(" ",end="")
    print(end='\n')




        
for height in range(1,rows+1):
    for width in range(1,columns+1):
        if(height==1 or height==rows):
            if(width==1 or width==columns):
                print("+",end='')
            else:
                print("-",end='')
        elif(width==1 or width==columns or width == columns-30 or width==columns-18 or width==columns-4):
            print("|",end='')
        else:
            print(" ",end="")
    print(end='\n')