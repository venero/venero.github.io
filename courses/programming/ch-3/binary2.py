f = 6.1875
p = 0
while (f*(2**p))%1 != 0:
    p += 1
n = int(f*(2**p))

result = ''
if n == 0:
    result = '0'
while n > 0:
    result = str(n%2)+result
    n = n // 2

for i in range(p - len(result)):
    result = '0' + result

if f % 1 != 0:
    result=result[0:-p]+"."+result[-p:]
else:
    f = int(f)

print(str(f)+"(decimal) = "+str(result)+"(binary)")