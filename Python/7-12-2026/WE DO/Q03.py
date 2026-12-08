# Creating a List
# Count accepted readings

actions=int(input("Enter no. of integers going to check: "))
count=0
for i in range(0,actions):
    num=int(input("Enter the Integer: "))
    if(num>0):
        count+=1
    elif(num<0):
        continue
    else:
        break
print("Accepted: ",count)