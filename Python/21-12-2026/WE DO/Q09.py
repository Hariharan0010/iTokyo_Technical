try:
    with open("21-12-2026/WE DO/Stude3nts.txt","r") as a:
        content = a.read()
except FileNotFoundError:
    print("File not found")
