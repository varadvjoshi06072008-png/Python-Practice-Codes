lis = [i for i in range(11)]
lis.append(0)
ele = int(input("Enter element to insert"))
pos = int(input("Enter Position"))
if pos >= 0 and pos < len(lis):
   for i in range((len(lis)-1), pos, -1):
      lis[i] = lis[i-1]
      lis[pos] = ele
print(lis)
print("Loop Finished")