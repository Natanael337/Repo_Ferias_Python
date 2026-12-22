'''
Exercicío 22 - Crie um programa que leia o nome completo de uma pessoa e mostre o nome inteiramente em
maiúsculas, inteiramente em minúsculas, quantas letras o nome tem ignorando os espaços e quantas letras
tem o primeiro nome. |
"Curso em Vídeo" - 22/12/2026
'''

nome = input('Digite o Seu Nome: ')
print(f'Seu Nome Inteiramente em Maiúsculas: {nome.upper()}')
print(f'Seu Nome Inteiramente em Minúsculas: {nome.lower()}')
limpo = nome.replace(' ', '')
qtd = len(limpo)
print(f'A Quantidade de Letras do Seu Nome é: {qtd}')
primeiro = nome.split()[0]
qtdp = len(primeiro)
print(f'A Quantidade de Letras do Primeiro Nome é: {qtdp}')

#Recursos Utilizados:
#Funções: input(x1), print(x4), len(x2)
#Variáveis: nome, limpo, qtd, primeiro, qtdp
#Métodos: .upper(x1), .lower(x1), .replace(x1), .split(x1)
