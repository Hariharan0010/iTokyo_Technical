quantity = int(input("Enter the quantity: "))
unit_price = float(input("Enter the unit_price: "))
discount_percent = float(input("Enter the discount_percent: "))

subtotal = quantity * unit_price
discounted_amount = subtotal - (subtotal * discount_percent / 100)
tax = discounted_amount * 0.05
final_amount = discounted_amount + tax

print(f"{subtotal:.2f}")
print(f"{discounted_amount:.2f}")
print(f"{final_amount:.2f}")