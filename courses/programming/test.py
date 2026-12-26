import math

a = "asdf"
b = "tyer"
c = (a,b)
print(a)
print(b)

print(math.radians(31.2304))

digs = '31010418960101000'
if len(digs) != 17 or digs.isdigit() == False:
    print('incorrect input')
else:
    print('身份证第18位: '+ ['1', '0', 'X', '9', '8', '7', '6', '5', '4', '3', '2'][sum([int(digs[i]) * [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2][i] for i in range(17)]) % 11])
