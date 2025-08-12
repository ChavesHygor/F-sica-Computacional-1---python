a = [[1, 2], [3, 4]]
b = [[5, 3], [1, 0]]

soma = [[0, 0], [0, 0]]
sub = [[0, 0], [0, 0]]
mult = [[0, 0], [0, 0]]

#soma
for i in range(0, len(a)):
    for j in range(0, len(b)):
        soma[i][j] = a[i][j] + b[i][j]
print('A soma de A + B é: {}'.format(soma))

#sub
for i in range(0, len(a)):
    for j in range(0, len(b)):
        sub[i][j] = a[i][j] - b[i][j]
print('A Subtração de A - B é: {}' .format(sub))

#mult
for i in range (0 , len(b)):
    for j in range (0, len(b)):
        for r in range (0, len(b)):
            mult[i][j] = a[i][r] * b[r][j] + mult[i][j]
            print(mult)
print ('A multiplicação A * b é = {}' .format(mult))
