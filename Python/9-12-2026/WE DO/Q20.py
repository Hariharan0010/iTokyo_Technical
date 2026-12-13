customer_id = input("Enter Customer ID: ")
quantity = int(input("Enter Quatity: "))
price = float(input("Enter Price: "))
member_flag = int(input("Enter Member_flag: "))

member = bool(member_flag)

subtotal = quantity * price

if member and subtotal >= 250:
    subtotal -= 25

print(customer_id)
print(member)
print(f"{subtotal:.2f}")
print(type(subtotal).__name__)