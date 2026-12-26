def create_multiplier(n):
    def multiplier(x):
        return x * n
    return multiplier

times_2 = create_multiplier(2)
times_3 = create_multiplier(3)

print(times_2(10))
print(times_3(6))
