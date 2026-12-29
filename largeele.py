lis = [23,34,223,12,53,23,54,32,23,54,23,54,43,32]
lar = lis[0]
for i in range(len(lis)-1):
    if lis[i] >= lar:
        lar = lis[i]
print(lar)
