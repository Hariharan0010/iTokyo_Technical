numbers = (10, 20, 10, 30, 10, 40)
search = 10

# count = numbers.count(search)
# print(f"{search} appears: {count} time")

# or 

count=0
for i in numbers:
    if(i==search):
        count+=1
print(f"{search} appears: {count} time")