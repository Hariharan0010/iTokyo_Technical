# Creating a List
# Find primes in a range

start=int(input("Enter the starting range: "))
end=int(input("Enter the End range: "))
sum=0
for number in range(start,end+1):
    for j in range(2,number):
        if(number%j!=0):
            print(number)
            sum+=number
            break
        else:
            break
print("Sum of the given primes: ",sum)