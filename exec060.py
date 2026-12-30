'''
Exercicío 60 - Faça um programa que leia um número qualquer e mostre o seu fatorial. |
"Curso em Vídeo" - 30/12/2026
'''

from math import factorial
c = 0
n = int(input('Digite um Número Inteiro: '))
fatorial = factorial(n)
print(f'{n}! = ', end='')
while c != n:
    atual = n - c
    print(f'{atual}x' if atual > 1 else f'{atual} = ', end= '' )
    c+=1
print(fatorial)

#Recursos Utilizados: 
#Funções: input(x1), print(x3), factorial(x1)
#Variáveis: c, n, fatorial, atual
#Módulos: math
#Estruturas de Repetição: while(x1)

   
