# import math
# angulo = float(input('digite o angulo: '))
# seno = math.sin(math.radians(angulo))
# print(f'o seno é de: {seno:.2f} ')
# cosseno = math.cos(math.radians(angulo))
# print(f'cosseno de: {cosseno:.2f}')
# tangente = math.tan(math.radians(angulo))
# print(f'tangente é: {tangente:.2f}')

# sem tantos maths
from math import radians, sin, cos, tan
angulo = float(input('digite o angulo: '))
seno = sin(radians(angulo))
print(f'o seno é de: {seno:.2f} ')
cosseno = cos(radians(angulo))
print(f'cosseno de: {cosseno:.2f}')
tangente = tan(radians(angulo))
print(f'tangente é: {tangente:.2f}')


#aprendizado aleatorio
# print("Esta é a primeira linha.\nEsta é a segunda linha.")
# print("Colunas:\tColuna A\tColuna B")

# # Exemplo de continuação de linha
# long_string = "Esta é uma string muito longa que " \
#               "continua na próxima linha para melhorar " \
#               "a legibilidade."
# print(long_string)