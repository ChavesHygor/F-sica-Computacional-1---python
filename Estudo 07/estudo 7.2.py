x = [0.1, 0.3, 0.7, 1.3, 2.0, 3.2]
soma_x = 0
y = 0

for i in range (0, len(x)):
    soma_x = soma_x + x[i]
    media_x = soma_x/len(x)
print('media de x = {}' .format(media_x))

for i in range (0, len(x)):
    y = x[i]**2 +1 + y
    media_y = y/len(x)
print('media de y = {}' .format(media_y, 1))
