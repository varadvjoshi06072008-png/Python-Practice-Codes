#reverseing the list without using built-in function
lis = [10,23,34,643,23,533,2,12,43,45,3.23,23]
leg = len(lis)
for i in range(leg//2):
    lis[i], lis[(len(lis)-1)-i] = lis[(len(lis)-1)-i], lis[i]
print(lis)
