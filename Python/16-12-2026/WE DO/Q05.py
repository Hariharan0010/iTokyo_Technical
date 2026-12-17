First = ["Asha", "Bala", "Asha"]
second = ["Bala", "Chitra"]
all_attendees = []
first_only = []
second_only = []
for i in First:
    if(i not in all_attendees ):
                all_attendees.append(i)
    if(i not in second and i not in first_only):
          first_only.append(i)

for j in second:
    if(j not in all_attendees ):
        all_attendees.append(j)
    if(j not in First and j not in second_only):
        second_only.append(j)

print("All Attendees: ",all_attendees)
print("\nFirst Only: ",first_only)
print("\nSecond Only: ",second_only)
