'''
Exercicío 28 - Escreva um programa que faça o computador "pensar" em um número inteiro entre 0 e 5 e peça
para o usuário tentar descobrir qual foi o número escolhido pelo computador. O programa deve informar se 
o usuário venceu ou perdeu.|
"Curso em Vídeo" - 22/12/2026
'''

from random import randint

print(f'Estou Pensando em Um Número Entre 0 e 5...')
pensamento = randint(0, 5)
numero = int(input('Em Que Número eu Pensei? '))
if numero == pensamento:
    print(f'Você Acertou! O Número em Que Eu Pensei foi: {numero}')
else:
    print(f'Você Errou! O Número em Que Eu Pensei foi: {pensamento}')

#Recursos Utilizados:
#Funções: print(x3), input(x1), randit(x1)
#Variáveis: pensamento, numero
#Módulos: random
#Estruturas Condicionais: if(x1), else(x1)
