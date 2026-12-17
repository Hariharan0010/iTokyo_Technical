string1=input("Enter the First stirng: ")
string2=input("Enter the Second stirng: ")
given_1 = string1.replace(" ","")
given_2= string2.replace(" ","")
count,count_1=0,0
for i in string1:
    count+=1
for i in string2:
    count_1+=1
print("The Size of the first string: ",count)
print("The Size of the second string: ",count_1)