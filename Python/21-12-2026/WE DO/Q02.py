FileHandle = open("21-12-2026/WE DO/Students.txt","r")
try:
    lines=FileHandle.readline()
    lines1=FileHandle.readline()
    print(lines)
    print(lines1)
except:
    print("Exception")

finally:
    print("Complete the Execution")
    FileHandle.close()
 