fileHandle = open("Input1.txt","r")
try:
    line = fileHandle.readline()
    print(line)
except:
    