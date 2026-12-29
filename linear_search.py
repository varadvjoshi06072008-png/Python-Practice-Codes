lis = [32,34,23,53,23,5,6,5,42,78,86,55,37,97,54]
ind:list = []
ele = int(input("Enter Number"))

for i in range(len(lis)):
    if lis[i] == ele:
        ind.append(i)

print(f'element present at {ind}')
