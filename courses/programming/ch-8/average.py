total = 100
count = 10

# average = total/count
# print('Average = '+str(average))

try:
    average = total/count
    print('Average = '+str(average))
except ZeroDivisionError:
    print('count is 0, average undefined.')

print('Now here')

