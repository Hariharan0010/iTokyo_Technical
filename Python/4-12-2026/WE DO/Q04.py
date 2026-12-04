#Three-Digit Number or not
#Program Begins

a = int(input("Number = "))
count=0
while(a>0):
        count+=1
        a=a/10
if(count == 3):
        print("Yes, it is a three-digit number.")    
else:
        print("No, not a three-digit number.")


#Program ends