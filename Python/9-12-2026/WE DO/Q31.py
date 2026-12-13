count = 0
total = 0

while True:
    num = int(input("Enter the Count: "))

    if num == -1:
        break

    count += 1
    total += num

print("Number of Entries: ",count)
print("Total of counts entred: ",total)