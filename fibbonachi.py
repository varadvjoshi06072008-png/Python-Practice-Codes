def fib(n):
    a = 0
    b = 1
    for i in range(1, n):
        sum = a + b
        a, b = b, a + b
        print(sum)
    return sum
print(fib(10))