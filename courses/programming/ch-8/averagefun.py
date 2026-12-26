def average(total, count):
    try:
        avg = total/count
    except ZeroDivisionError:
        print('count is 0, average undefined.')
    # except TypeError:
    #     average(int(total), int(count))
    else:
        print('Average = '+str(avg))
    finally:
        print('Finally')

average(100, 10)
# average(100, 0)
# average('100', '0')