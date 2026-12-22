'''
Exercicío 26 - Faça um programa que leia uma frase pelo teclado e mostre quantas vezes aparece a letra
"A", em que posição ela aparece pela primeira vez e em que posição aparece pela última vez. |
"Curso em Vídeo" - 22/12/2026
'''

frase = input('Digite Uma Frase: ')
frase = frase.strip()
frase = frase.lower()
qtd = frase.count('a') 
primeira = frase.find('a') + 1
ultima = frase.rfind('a') + 1
print(f'A Letra "A" Apareceu {qtd} Vezes na Frase. \nA Primeira Letra Apareceu na Posição: {primeira} \nA Última Letra Apareceu na Posição: {ultima}')

#Recursos Utilizados:
#Funções: input(x1), print(x1)
#Variáveis: frase, qtd, primeira, ultima
#Métodos: .strip(x1), .lower(x1), .count(x1), .find(x1), .rfind(x1)
