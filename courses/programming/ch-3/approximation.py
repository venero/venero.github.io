for i in range(10):
    a = (i+1)/10
    b = i/10
    if a - 0.1 == b:
        print(str(a) + " - 0.1 == " + str(b))
    else:
        print(str(a) + " - 0.1 != " + str(b))