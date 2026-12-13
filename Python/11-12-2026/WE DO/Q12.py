numbers = (10, 20, 30, 40, 50)
element = int(input("Entert the element: "))
if(element in numbers):
    print("Index =", numbers.index(element))
else:
    print("The element is not in the numbers list.")