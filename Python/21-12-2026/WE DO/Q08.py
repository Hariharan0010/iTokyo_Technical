try:
    with open("21-12-2026/WE DO/Students.txt","r") as FileHandle:
        line = FileHandle.read()
        print(line)
except Exception:
    print("Execption")
finally:
    FileHandle.close()
