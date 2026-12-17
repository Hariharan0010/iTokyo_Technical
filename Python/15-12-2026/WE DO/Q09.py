string = input("Enter the string: ")
i=string.replace(" ","").lower()
r=i[::-1]
print(i)
if(i == r):
    print("Palindrome")
else:
    print("Not a Palindrome")