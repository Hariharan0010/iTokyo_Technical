quantity = int(input("Enter the quatity: "))
unit_price = float(input("Enter the unit price: "))

subtotal = quantity * unit_price

if subtotal >= 2000:
    discount = subtotal * 0.10
elif subtotal >= 1000:
    discount = subtotal * 0.05
else:
    discount = 0

if discount > 300:
    discount = 300

payable = subtotal - discount

print(f"Subtotal: {subtotal:.2f}")
print(f"Discount: {discount:.2f}")
print(f"Amount Payable: {payable:.2f}")