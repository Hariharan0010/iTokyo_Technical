def check_prime(n):
    count = 1
    for i in range(2,n+1):
        if(n%i==0):
            count+=1
    if(count>2):
        print("Not a Prime number")
    else:
        print("It is a Prime number")

number= int(input("Enter the number: "))
check_prime(number)