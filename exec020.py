'''
Exercicío 20 - Um professor quer sortear a ordem de apresentação de trabalhos de seus quatro alunos. Faça
um programa que leia o nome dos quadro alunos e mostre a ordem sorteada. |
"Curso em Vídeo" - 22/12/2026
'''

from random import shuffle 

a1 = input('Digite o Nome do Primeiro Aluno: ')
a2 = input('Digite o Nome do Segundo Aluno: ')
a3 = input('Digite o Nome do Terceiro Aluno: ')
a4 = input('Digite o Nome do Quarto Aluno: ')
alunos = [a1, a2, a3, a4]
shuffle(alunos)
print(f'Ordem das Apresentações: {alunos}')

#Recursos Utilizados: 
#Funções: input(x4), print(x1), shuffle(x1)
#Variáveis: a1, a2, a3, a4
#Módulos: math
#Estruturas de Dados: alunos[lista]
