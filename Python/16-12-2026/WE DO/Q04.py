raw_scores  = [70,-1,90,70,90,101,85]
scores = []
highest,second_highest = 0,0
for i in raw_scores:
    if(i>=0 and i<=100):
        scores.append(i)
        if i > highest:
            second_highest = highest
            highest = i
        elif i > second_highest and i != highest:
            second_highest = i
print("Valid Scores: ",scores)
print("\n Highest Score",highest)
print("\n Second Highest Score",second_highest)