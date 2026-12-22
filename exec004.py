'''
Exercicío 4 - Faça um programa que leia algo pelo teclado e mostre na tela o seu tipo primitivo e 
todas as informações possíveis sobre ele. |
"Curso em Vídeo" - 18/12/2026
'''

algo = input('Digite Algo: ')
print(f'O Tipo Primitivo Desse Valor é: {type(algo)}')
print(f'O Valor Possui Somente Espaços? {algo.isspace()}')
print(f'O Valor é Um Número? {algo.isnumeric()}')
print(f'O Valor é Alfabético? {algo.isalpha()}')
print(f'O Valor é Alfanumérico? {algo.isalnum()}')
print(f'O Valor Está Inteiramente em Maiúsculas? {algo.isupper()}')
print(f'O Valor Está Inteiramente em Minúsculas? {algo.islower()}')
print(f'O Valor Está Capitalizado? {algo.istitle()}')


#Recursos Utilizados: 
#Funções: type(x1)
#Variáveis: algo
#Métodos: .isspace(x1), .isnumeric(x1), .isalpha(x1), .isalnum(x1), .isupper(x1), .islower(x1), .istitle(x1)
