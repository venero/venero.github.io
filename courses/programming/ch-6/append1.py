univ = ["SJTU"]
year = [1896]

univ += ["FDU"]
year += [1905]

for u in univ:
    print(u)
for v in year:
    print(v)

for i in range(2):
    print(univ[i] + " since " + str(year[i]))
