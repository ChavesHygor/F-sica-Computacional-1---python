C = -0.7
H = +0.1
Mol = [C, H, H, H, C, H, H, H]
print (Mol)
Mol_soma = 0.0
for i in range (0, len(Mol)):
    Mol_soma = Mol[i] + Mol_soma
print(Mol_soma)
