Robotics = {"K1","K2","K3","K5"}
Electronics = {"K2","K4","K5","K6"}
print("Robotics: ",Robotics,'\n')
print("Electronics: ",Electronics,'\n')
print("All Equipment Codes: ",Robotics|Electronics,'\n')
print("Shared Codes: ",Robotics&Electronics,'\n')
print("Exclusive codes of Robotics Equipment: ",Robotics-Electronics,'\n')
print("Exclusive codes of Electronics Equipment: ",Electronics-Robotics,'\n')
print("symmetric difference of Robotics and Electronics: ",Electronics^Robotics,'\n')
print("Is Symmetric Difference of Robotics and Electronics matches its combination of Excluisve codes: ",(Electronics^Robotics)==((Robotics-Electronics)|(Electronics-Robotics)))

