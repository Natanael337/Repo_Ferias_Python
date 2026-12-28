'''
Exercicío 41 - A Confederação Nacional de Natação precisa de um programa que leia o ano de nascimento
de um atleta e informe sua categoria, de acordo com sua idade: até 9 anos - Mirim, até 14 anos - Infantil,
até 19 anos - Junior, até 25 anos - Sênior, acima de 25 anos - Master.|
"Curso em Vídeo" - 28/12/2026
'''

from datetime import date
atual = date.today().year
nascimento = int(input(f'Informe o Ano de Nascimento do Atleta: '))
idade = atual - nascimento

if idade <= 9: 
    print(f'Idade do Atleta: {idade} - Categoria: MIRIM')
elif idade > 9 and idade <= 14:
    print(f'Idade do Atleta: {idade} - Categoria: INFANTIL')
elif idade > 14 and idade <= 19:
    print(f'Idade do Atleta: {idade} - Categoria: JUNIOR')
elif idade > 19 and idade <= 25:
    print(f'Idade do Atleta: {idade} - Categoria: SÊNIOR')
else: 
    print(f'Idade do Atleta: {idade} - Categoria: MASTER')

#Recursos Utilizados:
#Funções: input(x1), print(x5)
#Variáveis: atual, nascimento, idade
#Operações: Subtração[-](x1)
#Métodos: today()
#Módulos: datetime
#Classes: date
#Atributos: year
#Estruturas Condicionais: if(x1), elif(x3), else(x1)
