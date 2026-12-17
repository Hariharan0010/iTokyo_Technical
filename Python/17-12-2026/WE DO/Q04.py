def discount_bill(bill,discount):
    return(bill-(bill*(discount/100)))

def print_bill(b,d,perpaid):
    print("The Total amonut would be:",discount_bill(b,d)+perpaid)

bill = int(input("Enter the Bill amount: "))
discount = int(input("Enter the Discount in percentage: "))
prepaid = int(input("Enter the amount already paid(prepaid): "))

print_bill(bill,discount,prepaid)