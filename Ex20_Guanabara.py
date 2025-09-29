import random
aluno_um = str(input('Digite o primeiro aluno:'))
aluno_dois = str(input('Digite o segundo aluno:'))
aluno_tres = str(input('Digite o terceiro aluno:'))
aluno_quatro = str(input('Digite o quarto aluno:'))

lista_alunos = [aluno_um, aluno_dois, aluno_tres, aluno_quatro]
ordem = random.shuffle(lista_alunos)
# shuffle para reordenar de forma aleatoria

print(lista_alunos)