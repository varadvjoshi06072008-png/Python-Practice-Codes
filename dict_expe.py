lis : list = []
dic : dict = {
    'Hello' : 'suhani',
    10.43 : 'Swanand',
    'salary' : 10203,
    102030 : 10.00
}
print(dic.keys())
print(dic.values())
for i, j in dic.items():
    print(i)
    if j == 'Swanand' : lis.pop(i)
print(dic)
print(lis)