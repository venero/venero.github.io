L = [1,2,3,4,5,6,7,8,9,10]
numSearch = 0

def search(L, e):
    global numSearch
    for i in range(len(L)):
        numSearch += 1
        if L[i] == e:
            return True
        if L[i] > e:
            return False
    return False


search(L,3)
print("Search: "+str(numSearch))