roll=input("Number: ")
temp=len(roll)
if(temp<5):
    for i in range(5-temp):
        print("0",end='')
    print(roll)
