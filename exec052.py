'''
Exercicío 52 - Faça um programa que leia um número inteiro e diga se ele é ou não um número primo.|
"Curso em Vídeo" - 29/12/2026
'''

divisoes = 0
n = int(input('Digite um Número Inteiro: '))
for c in range(1, n + 1, 1):
    if n % c == 0:
        divisoes+=1
        print(f'\033[33m{c}\033[m',end=' ')
    else:
        print(f'\033[31m{c}\033[m', end=' ')

if divisoes == 2:
    print(f'\nO Número {n} foi Divisível {divisoes} Vezes \nE Por Isso É Primo!')
else:
    print(f'\nO Número {n} foi Divisível {divisoes} Vezes \nE Por Isso Não É Primo!')

#Recursos Utilizados:
#Funções: input(x1), print(x4)
#Variáveis: divisoes, n
#Estruturas Condicionais: if(x2), else(x2)
#Estruturas de Repetição: for(x1)
