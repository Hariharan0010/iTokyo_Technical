n=int(input("n = "))
if(n==0):
    count = 1
else:
    count=0
    while n>0:
        n//=10
        count+=1
print("Count = ",count)