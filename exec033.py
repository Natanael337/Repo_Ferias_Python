'''
Exercicío 33 - Faça um programa que leia três números e mostre qual é o maior e qual é o menor.|
"Curso em Vídeo" - 23/12/2026
'''

maior = -999999
menor = 999999
n1 = float(input('Digite o Primeiro Número: '))
if n1 >= maior:
    maior = n1
if n1 <= menor:
    maior = n1
n2 = float(input('Digite o Segundo Número: '))
if n2 >= maior:
    maior = n2
if n2 <= menor:
    menor = n2
n3 = float(input('Digite o Terceiro Número: '))
if n3 >= maior:
    maior = n3
if n3 <= menor:
    menor = n3

print(f'Dentre os Números Digitados o Maior foi {maior} e o Menor foi {menor}')

#Recursos Utilizados:
#Funções: input(x3), print(x1)
#Variáveis: maior, menor, n1, n2, n3
#Estruturas Condicionais: if(x6)
