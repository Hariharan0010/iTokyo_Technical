FileHandle = open("21-12-2026/WE DO/Students.txt","r")
try:
    lines=FileHandle.readlines()
    print(lines)
except:
    print("Exception")

finally:
    print("Complete the Execution")
    FileHandle.close()
 