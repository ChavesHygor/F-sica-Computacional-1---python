x = [0, 1, 2]
y = [3, 5, 5]
prod_escal = 0
for i in range(0, len(x)):
    prod_escal = x[i] * y[i] + prod_escal
print(prod_escal)
