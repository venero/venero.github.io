namelist = "党唐朱马潘麻李邢梁黄蒋刘沈祝赵孟郭冯耿于向伍胡王傅吴林霓金张龙谢"

# print(len(namelist))

def makecard():
    for i in range(5):
        card = ""
        for j in range(32):
            if (j//(2**i)%2 == 1):
                card += namelist[j]
        print(card)

def guessname(input):
    index = 0
    for i in range(len(input)):
        index += 2**(input[i]-1)
    # print(index)
    return namelist[index]

# makecard()