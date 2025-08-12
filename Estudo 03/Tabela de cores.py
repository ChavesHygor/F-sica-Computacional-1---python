violet = '\033[35m'
blue = '\033[1;34m'
green = '\033[1;32'
yellow = '\033[0;l32m'
orange = '\033[33m'
red = '\033[1;31m'
reset = '\033[0;0m'
fundred = '\033[41m'
black = '\033[30m'
while True:
   x = int(input("Digite o comprimento de onda:"))
   if 380 <= x < 450:
      print(violet + "Violet" + reset)
   elif 450 <= x < 495:
        print(blue + "Blue" + reset)
   elif 495 <= x < 570:
        print(green + "Green" + reset)
   elif 570 <= x < 590:
        print(yellow + "Yellow" + reset)
   elif 590 <= x < 620:
        print(orange + "Orange" + reset)
   elif 620 <= x < 750:
        print(red + "red" + reset)
   else:
        print(fundred + "Valor definido entre 380 e 750!" + reset)
