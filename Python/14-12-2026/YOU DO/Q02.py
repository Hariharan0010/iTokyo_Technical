active_ids={"V01","V02","V04"}
for ids in active_ids:
    print(ids,end=' ')
print('\n')
active_ids.add("V03")
active_ids.update({"V04","V05"})
active_ids.remove("V02")
active_ids.discard("V09")
print("Final Count",len(active_ids),'\n')
print("Remainig IDs: ",active_ids)