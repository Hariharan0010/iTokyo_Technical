#Creating a List
#Skip Diagonal in Grid(Nested Continue)

num=int(input("Enter the no. of Rows/columns the grid has: "))

for i in range(1,num+1):
    for j in range(1,num+1):
        if(i==j):
            print("✕",end=' ')
        else:
            print("✓",end=' ')
    print(end="\n")