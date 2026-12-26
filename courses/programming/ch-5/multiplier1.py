def create_adder(n):
    return lambda x: x + n

def create_multiplier(n):
    return lambda x: x * n

def cal(func, x):
    return func(x)

times_3 = create_multiplier(3)
plus_2 = create_adder(2)
result = cal(plus_2, cal(times_3, 5))
print(result)
print(cal(times_3, "ha"))