#Draw a diagonal cross

length  = int(input("Enter the length: "))
# if(length>=3 and length<=15 and length%2!=0):
for i in range(0,length):
        for j in range(0,length):
            # if((i == j) or ( j == (length-1)-i)): 
            if((i == j) or ( i+j==(length-1))): 
                print("*",end=" ")
            else:
                print(".",end=" ")
        print(end='\n')
# else:
#     print("The lenght of the matrix is have to be only in the range of 3 to 15 and it should be a odd number.")