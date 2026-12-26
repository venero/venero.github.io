if (Boolean expression):
    # block of code
else:
    # block of code

numXs=int(input('How many times should I print the letter X?'))
toPrint=''
if numXs==1:
    toPrint='X'
elif numXs==2:
    toPrint='XX'
elif numXs==3:
    toPrint='XXX'
# ...
print(toPrint)

numXs=int(input('How many times should I print the letter X?'))
toPrint=''
# concatenate X to toPrint numXs times
print(toPrint)