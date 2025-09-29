print ('_______WEBsystem - Requisição de aumento salárial________')
funcionario = str(input('informe seu nome:'))
salario_funcionario = float(input('informe seu salario atual R$:'))
print('Analisando... consta um reajuste salarial, liberado pela diretoria e RH.')

aumento = salario_funcionario + (salario_funcionario * 15 /100)
print(f'{funcionario}, seu ajuste salarial é de 15% ou seja de {salario_funcionario:.2f} para {aumento:.2f}.')

# melhorias do chat gpt .strip() e .replace(',','.')
# print ('_______WEBsystem - Requisição de aumento salárial________')
# funcionario = str(input('informe seu nome:'.strip()))
# salario_funcionario = float(input('informe seu salario atual R$:').replace(',','.'))
# print('Analisando... consta um reajuste salarial, liberado pela diretoria e RH.')

# aumento = salario_funcionario + (salario_funcionario * 15 /100)
# print(f'{funcionario}, seu ajuste salarial é de 15% ou seja de {salario_funcionario:.2f} para {aumento:.2f}.')