exam_score=int(input("Exam Score: "))
Maximum_score=int(input("Maximum Score: "))
output=(exam_score/Maximum_score)*100

print("{:^3.2f}".format(output),"%") # used a format function
