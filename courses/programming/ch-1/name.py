from guessmod import namelist

def guessname(input):
    index = 0
    for i in input:
        index += 2**(i-1)
    return namelist[index]

# e.g. appear in card 1, 4 and 5
print(guessname([1,4,5])+"同学你好！")