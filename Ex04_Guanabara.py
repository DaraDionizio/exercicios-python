
valor = input ('Digite algo:')
print(type(valor))
print('Só tem espaços?',valor.isspace())
print('é numerico?', valor.isnumeric())
print('é alfabetico?',valor.isalpha())
print('é alfanumerico?', valor.isalnum())
print('Está em caixa alto?',valor.isupper())
print("Esta em minusculo?",valor.islower())
print ('Está capitalizada?',valor.istitle())

# ou
# print (valor.isspace().isnumeric()) não é possivel pq é booleano