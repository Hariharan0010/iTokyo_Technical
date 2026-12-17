def check_prime(n):
    count = 1
    for i in range(2,n+1):
        if(n%i==0):
            count+=1
    if(count>2):
        return("Not a Prime number")
    else:
        return("2"
        "Prime number")

number= int(input("Enter the number: "))
print(check_prime(number))