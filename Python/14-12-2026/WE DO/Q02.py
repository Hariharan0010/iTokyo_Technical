equipment_codes={"MIC01", "CAM02","TRP03"}
for code in equipment_codes:
    print(code,end=" ")
print()
equipment_codes.add("LGT04")
for code in equipment_codes:
    print(code,end=" ")
print()
equipment_codes.update({"CAB05","BAT06"})
for code in equipment_codes:
    print(code,end=" ")
print()
equipment_codes = equipment_codes.union({"CAB01","CAB07","BAT01"})
for code in equipment_codes:
    print(code,end=" ")
print()
equipment_codes.remove("CAM02")
for code in equipment_codes:
    print(code,end=" ")
print()
equipment_codes.discard("MIX07")
for code in equipment_codes:
    print(code,end=" ")
print()
