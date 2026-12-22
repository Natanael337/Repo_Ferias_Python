'''
Exercicío 24 - Crie um programa que leia o nome de uma cidade e diga se ela começou ou não com o nome
"Santo". |
"Curso em Vídeo" - 22/12/2026
'''

cidade = input('Em Qual Cidade Você Nasceu? ')
cidade = cidade.strip()
cidade = cidade.lower()
print(f'O Nome da Cidade Se Inicia com "Santo"? {cidade.startswith('santo')}')

#Recursos Utilizados:
#Funções: input(x1), print(x1)
#Variáveis: cidade
#Métodos: .strip(x1), .lower(x1), .startswith(x1)
