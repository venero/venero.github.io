univ = ["SJTU"]
year = ["since", 1896]
info1 = [univ, year]
info2 = [["SJTU"], ["since", 1896]]

print("info1 =", info1)
print("info2 =", info2)
print(info1 == info2)

univ.append("(China)")

print("info1 =", info1)
print("info2 =", info2)
print(info1 == info2)
