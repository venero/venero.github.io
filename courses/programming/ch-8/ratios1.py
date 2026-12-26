def getRatios(v1, v2):
    ratios = []
    if len(v1) != len(v2):
        raise ValueError('Bad arguments')
    for index in range(len(v1)):
        v1Elt = v1[index]
        v2Elt = v2[index]
        if (type(v1Elt) not in (int, float))\
        or (type(v2Elt) not in (int, float)):
            raise ValueError('Bad arguments')
        if v2Elt == 0.0:
            ratios.append(float('NaN'))
            # NaN = Not a Number
        else:
            ratios.append(v1Elt/v2Elt)
    return ratios

try:
    print(getRatios([1,3,7,6], [1,2,0,3]))
    # print(getRatios([], []))
    # print(getRatios([1, 2], [3]))
except ValueError as msg:
    print(msg)
