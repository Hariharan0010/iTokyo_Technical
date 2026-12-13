n = int(input("Ente the number: "))

board = [[0] * n for _ in range(n)]

num = 1

for row in range(n - 1, -1, -1):

    if (n - 1 - row) % 2 == 0:
        for col in range(n):
            board[row][col] = num
            num += 1
    else:
        for col in range(n - 1, -1, -1):
            board[row][col] = num
            num += 1

for row in board:
    for value in row:
        print(f"|{value:3}", end="")
    print("|")