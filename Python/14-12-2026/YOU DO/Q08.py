n=int(input("n = "))
if(n==0):
    sum = 0
else:
    sum=0
    while n>0:
        sum=sum+(n%10)
        n//=10
        
print("Sum = ",sum)