print('a')
h_bar = 1.0
if h_bar == 1.0:
    print("h-bar ins't really unity! Resetting...")
    h_bar = 1.05457173*10**-34
print(h_bar)
print('\n \n \n')
print('b')
h_bar = 1
if h_bar == 1:
    print('h_bar isn´t really unity! Resetting...')
    h_bar = 1.05457173*10**-34
h = h_bar * 2 * 3.14159
print(h_bar, h)
print('\n \n \n')
print('c')
h_bar = 1.05457173*10**-34 if h_bar == 1.0 else h_bar
print(h_bar)
print('\n \n \n')
print('d')
quarks = {'up', 'down', 'top', 'bottom', 'charm', 'stranger'}
for quark in quarks:
    print(quark)
print('\n \n \n')
print('e')
for t in [3, 2, 1]:
    print("t-minus " + str(t))
print('blastoff')
print('\n \n \n')
print('f')
for t in [7, 6, 5, 4, 3, 2, 1]:
    if t%2==0:
        continue

    print('t-minus ' + str(t))
print('blastoff')
print('\n \n \n')
print('g')
for x in {"Gorgus", 0, True}:
    print(x)
print('\n \n \n')
print(h)
d = {'first': 'Albert',
     'last': 'Einstein',
     'birthday': [1879, 3, 14]}
print('keys:')
for key in d.keys():
    print(key)
print('\n======\n')
print('values:')
for value in d.values():
    print(value)
    print('\n======\n')
print('items: ')
for key, value in d.items():
    print(key, value)
print('\n \n \n')
print('i')
entries = [1, 10, 12.5, 65, 88]
results = {x: x**2 + 42 for x in entries}
print(results)
