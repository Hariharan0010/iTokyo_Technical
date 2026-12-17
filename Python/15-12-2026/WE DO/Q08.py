access_code=input("Enter the access code: ")
access_code=access_code.strip().upper()
print(access_code)
if("LAB" not in access_code):
    print("Rejected")
else:
    if("-" in access_code):
        print("Rejected")
    else:
        print("Accepted")
