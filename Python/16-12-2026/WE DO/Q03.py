numbers=[5,25,7,10,11,2,32]
even_Number=[]
odd_Number=[]
for i in numbers:
    if(i%2==0):
        even_Number.append(i)
    else:
        odd_Number.append(i)

print("Given Number: ",numbers)
print("\nEven Number: ",even_Number)
print("\nOdd Number: ",odd_Number)