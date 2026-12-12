no_of_over_due_days=int(input("Enter the no. of overdue days: "))
if(no_of_over_due_days==0):
    print("Rs. 0 ")
elif(no_of_over_due_days>=1 and no_of_over_due_days<=5):
    print("Rs. 2 per day: ",2*no_of_over_due_days)
elif(no_of_over_due_days>=6):
    print("Rs. 5 per day: ",5*no_of_over_due_days)
    