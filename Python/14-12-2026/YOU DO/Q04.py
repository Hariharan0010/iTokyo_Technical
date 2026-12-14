clinic = {"Name":"Green Clinic","City":"Coimbatore","Appoinment":{"A101":{"Patient":"Ravi","Time":"09:30","Status":"Confrimed"},"A102":{"Patient":"Nila","Time":"10:15","Status":"Pending"}}}
print("City: ",clinic["City"],'\n')
print("Nila's Appointment Time: ",clinic["Appoinment"]["A102"]["Time"],'\n')
clinic["Appoinment"]["A102"]["Status"]="Confrimed"
clinic["Appoinment"]["A101"].update({"Room":2})
for item in clinic["Appoinment"].items():
    print(item,end=" ")
