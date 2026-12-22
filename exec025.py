'''
Exercicío 25 - Crie um programa que leia o nome de uma pessoa e diga se ela tem "Silva" no nome. |
"Curso em Vídeo" - 22/12/2026
'''

nome = input('Digite o Seu Nome: ')
print(f'Tem "Silva" nom Seu Nome? {"silva" in nome.lower().split()}')

#Recursos Utilizados:
#Funções: input(x1), print(x1)
#Variáveis: nome
#Métodos: lower(x1), split(x1)
