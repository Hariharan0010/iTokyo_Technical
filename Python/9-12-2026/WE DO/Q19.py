vehicle = input("Ente the Vehicle code: ")

if vehicle not in ['B', 'C']:
    print("Invalid vehicle")
else:
    minutes = int(input("Enter No. of minutes: "))

    hours = (minutes + 59) // 60

    if vehicle == 'B':
        charge = hours * 15
    else:
        charge = hours * 30

    print("Billable Hours:", hours)
    print("Total Charge:", charge)