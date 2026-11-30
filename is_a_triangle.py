def is_a_triangle(a, b, c):
    if a + b < c or a + c < b or b + c < a:
        return False
    return True
a = int(input("Enter Side a"))
b = int(input("Enter Side b"))
c = int(input("Enter Side c"))
print(is_a_triangle(a, b, c))