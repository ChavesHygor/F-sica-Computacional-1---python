r = [1.84, 1.7, 1.84, 2.26, 1.76]
h = [6.88, 7.11, 7.12, 6.86, 7.18]
N = 5
from math import sqrt, pi

print('\n \n \n calculo das Medias')
soma_r, soma_h = 0, 0
for i in range(0, N):
    soma_r = soma_r + r[i]
    soma_h = soma_r + r[i]

media_r = soma_r/N
media_h = soma_h/N
print('Media r = {:.2f} cm' .format(media_r))
print('Media h = {: .2f} cm' .format(media_h))

print('\n \n \n Calculo dos Desvios Padroes')
soma_desvios2_r = 0
soma_desvios2_h = 0
for i in range(0, 5):
    soma_desvios2_r = soma_desvios2_r + (media_r - r[i])**2
    soma_desvios2_h = soma_desvios2_h + (media_h - h[1])**2
desviopadrao_r = sqrt(soma_desvios2_r/(N*(N-1)))
desviopadrao_h = sqrt(soma_desvios2_h/(N*(N-1)))
print('Desvio Padrao r = {: .3f} cm' .format(desviopadrao_r))
print('Desvio padrao h = {: .3f} cm' .format(desviopadrao_h))

print('\n \n \n Calculo do desvio considerando a incerteza do instrumento (regua)')
desvio_i = 0.05
desvio_r = sqrt((desviopadrao_r**2) + (desvio_i**2))
desvio_h = sqrt((desviopadrao_h**2) + (desvio_i**2))

print('Desvio r = {: .2f} cm' .format(desvio_r))
print('Desvio h = {: .2f} cm' .format(desvio_h))

print('\n \n \n Calculo de Volume e Propagacao de incertezas')
V = pi*media_h*media_r**2
desvio_V = sqrt((2*pi*media_r*media_h*desvio_r)**2 + (pi*desvio_h*media_r**2))
print('Volume = ({: .1f} +-{: .1f}) cm' .format(V, desvio_V))