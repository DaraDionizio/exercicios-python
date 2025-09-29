# VERSAO FEITA POR MIM E A CORRIGIDA ABAIXO:
# preco = float (input ('Digite o preço do produto desejado: R$'))
# print ('verificando... sim, você possui um desconto!')
# valor_final = preco / 0.05

# print(f'(Preço inicial: R${preco:.2f})\nSeu desconto é de 5%, ficando assim no valor total: R${valor_final:.2f}.')

#outra forma de fazer

preco = float (input ('Digite o preço do produto desejado: R$'))
print ('verificando... sim, você possui um desconto!')
valor_final = preco - (preco * 5 / 100)

print(f'(Preço inicial: R${preco:.2f})\nSeu desconto é de 5%, ficando assim no valor total: R${valor_final:.2f}.')