'''
Exercicío 19 - Um professor quer sortear um dos seus quatro alunos para apagar o quadro. Faça um programa
que o ajude, lendo o nome dos alunos e sorteando um nome aleatoriamente. |
"Curso em Vídeo" - 21/12/2026
'''

from random import choice

a1 = input('Digite o Nome do Primeiro Aluno: ')
a2 = input('Digite o Nome do Segundo Aluno: ')
a3 = input('Digite o Nome do Terceiro Aluno: ')
a4 = input('Digite o Nome do Quarto Aluno: ')
alunos = [a1, a2, a3, a4]
escolhido = choice(alunos)
print(f'O Aluno Escolhido foi: {escolhido}!')

#Recursos Utilizados: 
#Funçôes: input(x4), print(x1), choice(x1)
#Variáveis: a1, a2, a3, a4
#Módulos: math
#Estruturas de Dados: alunos[lista]
