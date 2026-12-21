fileHandle = open("C:/Hariharan/NSK/iTokyo_Technical/Python/21-12-2026/I DO/Input2.txt","r")
wrtieModeFile = open("Output3.text","w")
try:
    lines=fileHandle.read()
    print(lines)

    wrtieModeFile.write(lines);
except:
    print("Exception")

finally:
    print("Complete the Execution")
    fileHandle.close()
    wrtieModeFile.close()    