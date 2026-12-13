tens = int(input("Enter the 10's digit: "))
units = int(input("Enter the unit digit: "))

num = tens * 10 + units
rounds = 0

while num >= 10:
    product = 1

    while num > 0:
        digit = num % 10
        product *= digit
        num //= 10

    num = product
    rounds += 1

print(num)
print(rounds)