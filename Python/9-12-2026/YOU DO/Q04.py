n = int(input("Enter N: "))
count = 0
for row in range(n):
    for col in range(n):
        if row != col:
            count += 1
print("Count:", count)