n = int(input("Enter the number: "))

if n == 1:
    print("*")
else:
    for i in range(n):
        for j in range(2 * n - 1):

            if i == n - 1:
                print("*", end="")

            elif j == n - 1 - i or j == n - 1 + i:
                print("*", end="")

            else:
                print(" ", end="")

        print()