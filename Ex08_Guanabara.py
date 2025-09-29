metros = float (input('Digite uma distancia em metros:'))

#conversoes e atribuições dos resultados as variaveis cent e mm
cent = metros* 100
mm = metros * 1000
print(f'A medida de {metros}m corresponde a {cent}cm e {mm}mm')

#outra forma de fazer

print(f'A medida de {metros}m corresponde a {metros*100}cm e {metros *1000}mm')