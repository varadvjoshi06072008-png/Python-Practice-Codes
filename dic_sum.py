d1 : dict = {
    "aam" : "Sth",
    "sesh" : "Josi",
    }
d2 : dict = {
    "adam" : "Smih",
    "sarsh" : "Johi",
    }
d3 : dict = {
    "adm" : "Sith",
    "sarves" : "oshi",
    }
dic = {}
for item in (d1, d2, d3):
    for i, j in item.items():
        if i not in dic and j not in dic:
            dic[i] = j
print(dic)