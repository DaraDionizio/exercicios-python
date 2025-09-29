num = int (input('Digite um numero:'))
print(f'\n O dobro de {num} é {num * 2},\n o triplo de {num} é {num * 3},\n e a raiz quadrada de {num} é {num**(1/2)}.')

# para um codigo mais bonito podemos usar o :.2f para limitar o numero em 2 casas decimais.


#ou

# num = int (input('Digite um numero:'))
# print(f'\n O dobro de {num} é {num * 2},\n o triplo de {num} é {num * 3},\n e a raiz quadrada de {num} é {num ** 0.5}.')

#outra forma de fazer
import math
numero = float(input('Digite um numero para saber a raiz quadrada dele:'))
raiz = math.sqrt(numero)
print(f'é {raiz}.')