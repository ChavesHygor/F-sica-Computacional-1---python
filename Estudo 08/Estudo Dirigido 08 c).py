C = -0.7
H = +0.2
O = -0.8
Mol2 = [C, H, H, H, O, 2*H]
Mol2_soma = 0.0
for i in range(0, len(Mol2)):
    Mol2_soma = Mol2[i] + Mol2_soma
print(Mol2_soma)