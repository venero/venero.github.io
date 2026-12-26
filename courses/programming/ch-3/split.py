s = '2.2,3.3,4.4'
sp = s.split(",")

total = 0.0
count = 0
for c in sp:
    total += float(c)
    count += 1

if count != 0:
    print('Average = ' + str(total/count))
else:
    print('Invalid input')