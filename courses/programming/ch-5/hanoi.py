def hanoi(n, A, B, C):
    if n == 1:
        print(A + " ---> " + C)
    else:
        # move tower of size n - 1 from A to B
        hanoi(n - 1, A, C, B)
        # move disk from A to C
        print(A + " ---> " + C)
        # move tower of size n - 1 from B to C
        hanoi(n - 1, B, A, C)

n = 3
hanoi(n, "A", "B", "C")
