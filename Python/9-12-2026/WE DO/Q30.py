n = int(input("Entet the nummber: "))

positive_count = 0
negative_count = 0
positive_sum = 0
negative_sum = 0

for i in range(n):
    num = int(input())

    if num > 0:
        positive_count += 1
        positive_sum += num

    elif num < 0:
        negative_count += 1
        negative_sum += num

print(positive_count)
print(negative_count)
print(positive_sum)
print(negative_sum)
print(n)