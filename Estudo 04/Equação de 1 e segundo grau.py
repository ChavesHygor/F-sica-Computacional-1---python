eq = input('Entre com o número que define o tipo de equação: ')
if eq == '1' or eq == '2':
    eq = int(eq)
    if eq == 1:
        print('O formato geral da equação do 1° grau ax+b=0')
        a = float(input('Digite o valor de a: '))
        b = float(input('Digite o valor de b: '))
        x = -b/a
        print ('x = ', x)
    if eq == 2:
        print('O formato geral da equação do 2º grau ax²+bx+c=0')
        a = float(input('Digite o valor de a: '))
        b = float(input('Digite o valor de b: '))
        c = float(input('Digite o valor de c: '))
        delta = float((b * b) - 4 * a * c)
        print("Delta igual a:", delta)
        if delta < 0:
            print("Equação não tem solução no conjunto dos reais.")
        elif delta == 0:
            print("Equação só possui uma raíz real.")
            x = -b / (2 * a)
            print("Raiz da equação: ", x)
        elif delta > 0:
            x1 = (-b + ((delta) ** (1 / 2))) / (2 * a)
            x2 = (-b - ((delta) ** (1 / 2))) / (2 * a)
            print("Equação possui duas raízes reais, são elas:")
            print("x1:", x1)
            print("x2:", x2)
