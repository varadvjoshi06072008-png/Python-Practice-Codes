dic : dict = {}
while True:
    name = input("enter name")
    if name == "" : break

    score = int(input("enter score"))
    if score not in range(11): continue

    if name in dic: dic[name] += (score,)
    else : dic[name] = (score,)
for name in sorted(dic.keys()):
    adding = 0
    count = 0
    for score in dic[name]:
        adding += score
        count += 1
    print(f'The average of{name} is',adding/count)