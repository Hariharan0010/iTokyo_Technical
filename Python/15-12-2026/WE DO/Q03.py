string = input("Enter the String: ")
given_string = string.lower()
count_even,count_odd = 0,0
for i in given_string:
    if(i == 'a'or i == 'e'or i == 'i'or i == 'o'or i == 'u'):
        count_even+=1
    else:
        count_odd+=1
print("No. of Vowles in the given string:",count_even)
print("No. of consonants in the given string:",count_odd)