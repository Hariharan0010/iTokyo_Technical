attendee = input("Enter attendee name: ")
quantity = int(input("Enter ticket quantity: "))
price = float(input("Enter price per ticket: "))
total = quantity * price

# 1. Percent (%) formatting
print("Receipt: %s | Tickets: %d | Total: $%.2f" % (attendee, quantity, total))

# 2. str.format() method
print("Receipt: {} | Tickets: {} | Total: ${:.2f}".format(attendee, quantity, total))

# 3. f-string
print(f"Receipt: {attendee} | Tickets: {quantity} | Total: ${total:.2f}")
