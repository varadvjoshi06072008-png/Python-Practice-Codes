lis:list = [23,43,23,64,76,87,64,38,85,43,26,86,53,64]
lar = max(lis)
sec_lar = lis[0]
for i in range(len(lis)-1):
    if lis[i] >= sec_lar and lis[i] < lar:
        sec_lar = lis[i]
print(sec_lar)