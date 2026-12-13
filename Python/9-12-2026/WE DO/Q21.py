kits = int(input("Enter No. of kits: "))
capacity = int(input("Enter carton capacity: "))

full_cartons = kits // capacity
remaining_kits = kits % capacity

print(full_cartons)
print(remaining_kits)