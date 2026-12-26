univ = ["SJTU", "since", 1896]
print(univ)
print("univ: " + str(id(univ)))
for i in range(len(univ)):
    print("univ["+str(i)+"]: "+str(id(univ[i])))

univ[0] = "FDU"
univ[2] = 1905
print(univ)
print("univ: " + str(id(univ)))
for i in range(len(univ)):
    print("univ["+str(i)+"]: "+str(id(univ[i])))
