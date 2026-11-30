def factorial(n):
    fact = 1
    if n <= 0: return None
    for i in range(2, n + 1):
        fact *= i
    return fact

print(factorial(6))

