def digitsum(func, input):
    output = 0
    for c in input:
        output += func(c)
    return output

print(digitsum(lambda c: int(c), "1234"))
# print(digitsum(lambda c: int(c) ** 2, "1234"))
# print(digitsum(lambda c: int(c) if c.isdigit() else 0, "1a2b3c4d"))
