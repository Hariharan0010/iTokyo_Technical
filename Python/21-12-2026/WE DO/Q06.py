try:
    fileHAndle = open("21-12-2026/WE DO/Students.txt",'a')
    fileHAndle.write("Suresh\n")
    fileHAndle.close()
    read = open("21-12-2026/WE DO/Students.txt",'r')
    lines = read.read()
    print(lines)
except:
    print("Exception")
finally:
    read.close()