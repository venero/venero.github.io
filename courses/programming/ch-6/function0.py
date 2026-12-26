def listing(x, L=[]):
    print(id(L))
    L.append(x)
    print(L)

listing(1)
listing(2)

print(listing.__defaults__)