a = int(input("Digite o valor de a: "))
b = int(input("Digite o valor de b: "))
c = int(input("Digite o valor de c: "))
d = int(input("Digite o valor de d: "))
for xi in range(-1000, 1000):
    xn = xi + 2
    y1 = a*xi**3 + b*xi**2 + c*xi + d
    y2 = a*xn**3 + b*xn**2 + c*xn + d

    if y1>0 and y2<0 :
        print(xi, xn)
    if y1<0 and y2>0 :
        print(xi, xn)
