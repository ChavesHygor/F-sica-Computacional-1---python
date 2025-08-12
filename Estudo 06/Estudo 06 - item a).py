soma = 0
a = int(input('Digite o primeiro i do somatorio: '))
n = int(input('Digite o ultimo i do somatorio: ')) + 1
for i in range(a, n):
    soma = soma + i**2
print(soma)