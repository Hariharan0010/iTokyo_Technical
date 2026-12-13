num = int(input("Enter the Number: "))

if num == 0:
    count = 1
else:
    count = 0
    while num > 0:
        count += 1
        num //= 10

print(count)