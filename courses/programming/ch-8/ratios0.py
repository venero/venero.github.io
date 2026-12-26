def getRatios(vect1, vect2):
    ratios = []
    for index in range(len(vect1)):
        try:
            ratios.append(vect1[index]/vect2[index])
        except ZeroDivisionError:
            ratios.append(float('nan'))
        except:
            raise ValueError('Bad arguments')
    return ratios

try:
    print(getRatios([1,3,7,6], [1,2,0,3]))
    # print(getRatios([], []))
    # print(getRatios([1, 2], [3]))
except ValueError as msg:
    print(msg)