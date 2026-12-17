def is_positive(n):
    if(n>0):
        print("Yes it is a positive integer.")
    else:
        print("Well it is a Negative integer.")
def no_of_composite_and_prime(n):
    count = 0
    count2=0
    for i in range(1,n+1):
        if(n%i==0):
            count+=1
        else:
            count2+=1    

number = int(input("Enter the number in between 1 to 10: "))
is_positive(number)
if(1<= number<=10):
    
    no_of_composite_and_prime(number)
else:
    print("Please enter the numebr within the range.")