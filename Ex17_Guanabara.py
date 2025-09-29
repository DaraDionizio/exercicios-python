cateto_oposto = float(input('1. Insira o cateto oposto:'))
cateto_adjacente = float(input('2. Insira o cateto adjacente:'))

comprimento = (cateto_oposto ** 2 + cateto_adjacente ** 2) ** 0.5
# comprimento = (cateto_oposto ** 2 + cateto_adjacente ** 2) ** 1/2
print(f'Hipotenusa é {comprimento}.')

#outra forma de fazer (com modulo)
import math
co = float(input('Cateto oposto: '))
ca = float(input('Cateto adjacente: '))
hi = math.hypot(co, ca)