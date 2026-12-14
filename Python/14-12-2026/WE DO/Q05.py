fees={"Python":2500,"C++":2000,"SQL":1800}
for item in fees.items():
    print(item)
print('\n')
for key in fees.keys():
    print(key,end=", ")
print('\n')
for value in fees.values():
    print(value,end=", ")
print('\n')
print(fees.get("Java"))
fees.update({"Python":2700})
fees.update({"Git":1200})
print('\n')
print(fees["SQL"])
fees.pop("SQL")

del fees["C++"]

for item in fees.items():
    print(item)
print('\n')
