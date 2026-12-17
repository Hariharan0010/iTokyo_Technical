msg = input("Enter the message: ")
count_letters,count_digits,count_spaces,count_other_symbols=0,0,0,0
for i in msg:
    if(i.isalpha()):
            count_letters+=1
    elif(i.isdigit()):
            count_digits+=1
    elif(i==' '):
                count_spaces+=1
    else:
        count_other_symbols+=1
print(f"\nThe Given number has {count_letters} no. of letters, {count_digits} no. of digits, {count_spaces} no. of spaces and also has {count_other_symbols} no. of other symbols.")
print("The Given number without any space: ",msg.replace(" ",""))