numbers = (10, 20, 10, 30, 10, 40)
element = int(input("Enter the Element: "))
if(element in numbers):
    count = numbers.count(element)
    print(element, "occurs", count, "times")
else:
    print("The element entred is not found in the numbers list.")