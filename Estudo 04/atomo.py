mp = 1.6726E-27
mn = 1.6749E-27
mu = 1.660539E-27
mhe4 = 4.002602*mu
A = 4
Z = 2
C = 2.998E+8
B = (Z*mp + (A-Z)*mn - mhe4)*C**2
B_MeV = 6.242E+12 * B
print('Energia de ligação do atomo do He4 = {}' .format(B))
print('{} Mev' .format(B_MeV))