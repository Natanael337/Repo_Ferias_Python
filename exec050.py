'''
Exercicío 50 - Desenvolva um programa que leia seis números inteiros e mostre a soma apenas daqueles que
forem pares. Se o valor digitado for ímpar, desconsidere-o.|
"Curso em Vídeo" - 29/12/2026
'''

soma = 0
for c in range (0, 6, 1):
    n = int(input(f'Digite o {c+1}° Número Inteiro: '))
    if n % 2 == 0:
        soma = soma + n

print(f'\nDentre os 6 Números Digitados, a Soma dos Valores Pares é: {soma}')

#Recursos Utilizados:
#Funções: input(x1), print(x1)
#Variáveis: soma, n, c
#Operações: Adição[+](x2)
#Estruturas Condicionais: if(x1)
#Estruturas de Repetição: for(x1)
