n = int(input("Enter number of values: "))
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
print("Positive Count:", positive_count)
print("Negative Count:", negative_count)
print("Positive Sum:", positive_sum)
print("Negative Sum:", negative_sum)
print("Total Entries:", n)