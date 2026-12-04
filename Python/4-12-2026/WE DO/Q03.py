#Voter Eligibility

#Program Begins
a=int(input("Age = "))
if(a>=0 and a<=120):
    if(a>=18):
        print("Eligible for vote.")
    else:
        print("Ineligible to vote.")
else:
    print("Enter the valid age.")
#Program ends