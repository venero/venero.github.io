fd = open("transcript.csv", "w")
fd.write("Courses,Credit,Grade\n")
fd.write("Computer Architecture,2,A\n")
fd.write("Discrete Mathematics,3,A\n")
fd.write("Compiler Principles,3,A-\n")
fd.write("Computability Theory,3,A\n")
fd.close()

fd = open('transcript.csv', 'r')
for line in fd:
    print(line[:-1])
fd.close()