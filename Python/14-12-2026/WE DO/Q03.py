morning_group = {101,102,103,106}
afternoon_group = {103,104,105,106}
print("Morning_group: ",morning_group)


print("Afternoon_group: ",afternoon_group)
print()
#union: 
print("Union: ",morning_group|afternoon_group)
print()
#Intersection: 
print("Union: ",morning_group&afternoon_group)
print()
#Moring only: 
print("Morning only: ",morning_group-afternoon_group)
print()
#Afternoon only: 
print("Afternoon only: ",afternoon_group-morning_group)
print()
#Symmetric difference: 
print("Symmetric difference: ",afternoon_group^morning_group)
