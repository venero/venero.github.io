L = [8,2,7,4,5,10,1,3,9,6]
numSearch = 0

def search(L, e):
    global numSearch
    for i in range(len(L)):
        numSearch += 1
        if L[i] == e:
            return True
    return False

search(L,3)
print("Search: "+str(numSearch))