'''
Exercicío 16 - Crie um programa que leia um número real qualquer pelo teclado e exiba na tela a
sua porção inteira. |
"Curso em Vídeo" - 21/12/2026
'''

from math import trunc
n1 = float(input('Digite um Número Real: '))
n2 = trunc(n1)
print(f'O Número Digitado foi {n1} e Sua Parte Inteira é {n2}.')

#Recursos Utilizados:
#Funções: input(x1), print(x1), trunc(x1)
#Variáveis: n1, n2
#Módulos: math
