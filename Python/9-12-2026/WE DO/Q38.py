lower = int(input("Enter the lower bound: "))
upper = int(input("Enter the upper bound: "))

count = 0

for num in range(lower, upper + 1):
    prime = True

    for i in range(2, num):
        if num % i == 0:
            prime = False
            break

    if prime:
        print(num)
        count += 1

print(count)