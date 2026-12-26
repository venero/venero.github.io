def printName(firstName, lastName, reverse):
    if reverse:
        print(lastName + ', ' + firstName)
    else:
        print(firstName + ' ' + lastName)

printName('San', 'Zhang', True)
printName('San', 'Zhang', reverse = True)
printName('San', lastName = 'Zhang', reverse = True)
printName(reverse = True, lastName = 'Zhang', firstName = 'San')

# Error? San Zhang? Zhang, San? 
# printName('San', 'Zhang', reverse = False)
# printName('San', reverse = False, lastName = 'Zhang')
# printName('San', 'Zhang')