univYear = {"SJTU":1896, "FDU":1905, "THU":1911, "PKU":1898}
univCity = {"SJTU":"Shanghai", "FDU":"Shanghai", "THU":"Beijing", "PKU":"Beijing"}

univYear["ZJU"] = 1897
univCity["ZJU"] = "Hangzhou"

for e in univYear:
    print(e + " was founded in " + str(univYear[e]))

univ1 = "SJTU"
univ2 = "FDU"
dist = univYear[univ2] - univYear[univ1]
print(univ1 + " was founded " + str(dist) + " years earlier than " + univ2)
