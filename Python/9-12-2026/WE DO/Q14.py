weight=int(input("Enter the Weight: "))
flag = int(input("Enter the is it Fragile Flag(0 or 1): "))
if(weight>20):
    print("Weight More than 20 kg is not accepted.")
else:
    if(flag==0):
        print("Padded Packing.")
    elif(flag==1):
        print("Standard Packing.")
    else:
        print("Enter only o or 1 in the Fragile flag.")