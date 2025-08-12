fib = [1,1]
while True:
      x = fib[-2] + fib[-1]
      if x%12 == 0:
          break
      fib.append(x)
print(fib)
print('\n \n \n')
primos = []
for n in range(2,52):
    count = 0
    for x in range(1, n+1):
        resto = n % x
        if resto ==0:
#          print('Resto igual a ZERO')
           count +=1
#       print(n, x, resto)
    if count==2:
#      print(str(n)+ ': primo')
       primos.append(n)
#   else:
#       print(str(n)+ ': não é primo')
print(primos)
