'''
Exercicío 32 - Faça um programa que leia um ano qualquer e mostre se ele é Bissexto.|
"Curso em Vídeo" - 23/12/2026
'''

from datetime import date

ano = int(input('Informe um Ano: '))

if ano == 0:
    ano = date.today().year
if ano % 4 == 0 and ano % 100 != 0:
    print(f'O Ano de {ano} é Bissexto!')
else:
    print(f'O Ano de {ano} Não é Bissexto!')

#Recursos Utilizados:
#Funções: input(x1), print(x2)
#Variáveis: ano
#Métodos: .today()
#Módulos: datetime
#Classes: date
#Atributos: year
#Estruturas Condicionais: if(x1), else(x1)
