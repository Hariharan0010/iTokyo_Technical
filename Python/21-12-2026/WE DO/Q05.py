try:
    FileHandle = open("21-12-2026/WE DO/Students.txt","r")
    lines=FileHandle.readlines()
    for i in lines:
        print(i,end="")
except:
    print("Exception")

finally:
    print("\nComplete the Execution")
    FileHandle.close()
