n=int(input("n = "))
digit_sum=0
digit_product=1
while(n>0):
    digit_sum+=(n%10)
    digit_product*=(n%10)
    n//=10
if(digit_sum==digit_product):
    print("Spy Number")
else:
    print("Not a Spy Number")