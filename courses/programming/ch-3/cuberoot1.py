# Find the cube root of a perfect cube
x = 27
ans = 0
while ans**3 < abs(x):
    ans += 1
if ans**3 != abs(x):
    print(str(x) + ' is not a perfect cube')
else:
    if x < 0:
        ans = 0 - ans
    print('Cube root of '+str(x)+' is '+str(ans))