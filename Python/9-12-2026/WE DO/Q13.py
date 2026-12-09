waiting_visitors=int(input("Enter the Number of waiting Visitors: "))
open_counters = int(input("Enter the Number of Counters Open: "))
if(open_counters==0):
    print("Open another Counter")
    print("Call Supervisor.")
else:
    if(waiting_visitors>10):
        print("Open another Counter")
    else:
        print("No Action Required")
