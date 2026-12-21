try:
    with open("21-12-2026/WE DO/Students.txt", "w") as writeModeFile:
        writeModeFile.write("Pooja\nKeerthi\nRevathi")

    with open("21-12-2026/WE DO/Students.txt", "r") as fileHandle:
        lines = fileHandle.read()
        print(lines)
except:
    print("Exception")

finally:
    print("Complete the Execution")

 