def ftin(ft, inc):
    return ft * 0.3048 + inc * 0.0254

def lbkg(lb):
    return lb * 0.45359237

def bmi(height : float, weight : float):

    if height < 1.0 or height > 2.5 or \
    weight < 20 or weight > 200:
        return None
    BMI = weight * height ** 2
    return BMI

print("Enter 0 in to get converter")
weight : float = float(input("Enter Weight"))
if weight == 0: 
    lb = float(int(input("Enter lb"))) 
    lbkg(lb)
    print(lbkg(lb))
    weight : float = float(input("Enter Weight"))

height : float = float(input("Enter Height"))
if height == 0:
    ft = float(input("Enter Ft"))
    inc = float(input("Enter inc"))
    print(ftin(ft, inc))
    height = float(input("Enter Height"))
ans : float = bmi(height, weight)
print(ans)