age = int(input("Enter age: "))
group_size = int(input("Enter group size: "))

if age < 5:
    price = 0
    category = "Free"
elif age <= 12:
    price = 60
    category = "Child"
elif age <= 59:
    price = 100
    category = "Adult"
else:
    price = 70
    category = "Senior"

total = price * group_size

if group_size >= 5 and total >= 300:
    total -= 50

print(category)
print(total)