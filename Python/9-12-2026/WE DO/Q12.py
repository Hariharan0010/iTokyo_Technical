meal_count=int(input("Meal Count: "))
price=float(input("Enter the Price Per meal: "))
bill=meal_count*price
print(f'Bill: {bill:.2f} Type: {type(bill)}')