# import math
from math import trunc

num_real = float(input('Digite um numero real:'))
num_truncate = trunc(num_real)
print(f"o {num_real} em sua porção inteira é {num_truncate}")

#outra forma de fazer

num_real = float(input('Digite um numero real:'.replace(',' ,'.')))
print(f'o {num_real} em sua porção inteira é {int(num_real)}')
