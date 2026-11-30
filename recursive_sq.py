def sq(base, expo):
    if expo == 0 : return 1
    return base * sq(base, expo-1)
print(sq(10, 17))