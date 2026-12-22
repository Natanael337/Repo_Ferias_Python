'''
Exercicío 27 - Faça um programa que leia o nome completo de uma pessoa e exiba o primeiro e o último nome
separadamente.|
"Curso em Vídeo" - 22/12/2026
'''

nome = input('Digite o Seu Nome: ')
separado = nome.split()
print(f'O Seu Primeiro Nome é: {separado[0]} \nO Seu Último Nome é: {separado[-1]}')

#Recursos Utilizados:
#Funções: input(x1), print(x1)
#Variáveis: nome
#Métodos: .split(x1)
#Estruturas de Dados: separado[lista]
