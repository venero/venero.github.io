from itertools import permutations

def solve(list24):

    result = [c for c in permutations(list24, 4)]
    
    symbols = ["+", "-", "*", "/"]
    
    list2 = []
    
    flag = False
    
    for one, two, three, four in result:
        for s1 in symbols:
            for s2 in symbols:
                for s3 in symbols:
                    if s1 + s2 + s3 == "+++" or s1 + s2 + s3 == "***":
                        express = ["{0}{1}{2}{3}{4}{5}{6}".format(one, s1, two, s2, three, s3, four)]
                    else:
                        express = ["(({0}{1}{2}){3}{4}){5}{6}".format(one, s1, two, s2, three, s3, four),
                                "({0}{1}{2}){3}({4}{5}{6})".format(one, s1, two, s2, three, s3, four),
                                "(({0}{1}({2}{3}{4})){5}{6})".format(one, s1, two, s2, three, s3, four),
                                "{0}{1}(({2}{3}{4}){5}{6})".format(one, s1, two, s2, three, s3, four),
                                "{0}{1}({2}{3}({4}{5}{6}))".format(one, s1, two, s2, three, s3, four)]
    
                    for e in express:
                        try:
                            if eval(e) == 24:
                                list2.append(e)
                                flag = True
                        except ZeroDivisionError:
                            pass
    
    list3 = set(list2)
    
    for c in list3:
        print("24 = " + c)
    
    if not flag:
        print("No valid solution")
