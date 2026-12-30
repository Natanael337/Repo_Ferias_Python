'''
Exercicío 56 - Desenvolva um programa que leia o nome, idade e sexo de 4 pessoas. No final do programa,
mostre: a média de idade do grupo, qual é o nome do homem mais velho e quantas mulheres têm menos de
20 anos.|
"Curso em Vídeo" - 30/12/2026
'''

menos20 = 0
maioridade = -9999
soma = 0
for c in range(0, 4, 1):
    nome = input(f'\nDigite o Nome da {c + 1}° Pessoa: ')
    idade = int(input(f'Informe a Idade da {c + 1}° Pessoa: '))
    sexo = input(f'Informe o Sexo da {c + 1}° Pessoa[M/F]: ')
    soma = soma + idade
    if sexo in ['M','m']:
        if idade >= maioridade:
            maisvelho = nome
    if sexo in ['F','f']:
        menos20+=1

media = soma / 4
print(f'\nMédia de Idade do Grupo: {media:.2f}')
print(f'Homem Mais Velho: {maisvelho}')
print(f'Quantidade de Mulheres Abaixo dos 20 Anos: {menos20}')

#Recursos Utilizados:
#Funções: input(x3), print(x3)
#Variáveis: menos20, maioridade, soma, nome, idade, sexo, media, maisvelho
#Operações: Adição[+](x4), Divisão[/](x1)
#Estruturas Condicionais: if(x2)
#Estruturas de Repetição: for(x1) 
