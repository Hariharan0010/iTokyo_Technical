try:
    FileHandle = open("21-12-2026/WE DO/Students.txt","r")
    line = FileHandle.read()
    print(line)
except Exception:
    print("Execption")
finally:
    FileHandle.close()
