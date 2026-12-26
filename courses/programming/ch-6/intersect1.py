def intersect(t1, t2):
    result = ()
    for e in t1:
        if e in t2:
            print("Before: " + str(id(result)))
            result += (e,)
            print("After:  " + str(id(result)) + "\n")
    return result

intersect((1, "a", 2), ("b", 2, "a"))
