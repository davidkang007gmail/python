def add(a, b):
    total = 0
    for i in range(a, b + 1):
        total += i
    return total


def mul(a, b):
    result = 1
    for i in range(a, b + 1):
        result *= i
    return result


a = int(input("起始值："))
b = int(input("終止值："))
x = add(a, b)
y = mul(a, b)
print(f"累加和為: {x}, 乘積值為：{y}")