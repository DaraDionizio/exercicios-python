print('(registro n°2343)')
kilometros_total = float(input('insira os km rodados aqui:'))
dias_reservados = int(input('insira os dias reservados:'))

preco_dias = dias_reservados * 60
preco_km = kilometros_total * 0.15

print(f'DIARIAS E KM:\n Kilometros rodados {kilometros_total}Km (0,15 por km) R${preco_km:.2f} \n Aluguel {dias_reservados} (60 por dia) R${preco_dias:.2f}')
print(f'TOTAL: R$ {preco_dias + preco_km:.2f}')



# GUANABARA
km = float(input('insira os km rodados aqui:'))
dias = int(input('insira os dias reservados:'))
valor = (dias * 60) + (km * 0.15)
print(f'TOTAL: R$ {valor}')

