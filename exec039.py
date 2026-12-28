'''
Exercicío 39 - Faça um programa que leia o ano de nascimento de um jovem e informe de acordo com sua 
idade, se ele ainda vai se alistar ao serviço militar, se é o momento dele se alistar, ou se já
passou o tempo dele se alistar. Informe o quanto tempo falta ou quanto tempo já se passou do prazo.|
"Curso em Vídeo" - 28/12/2026
'''

from datetime import date
atual = date.today().year
nascimento = int(input('Informe o Ano do Seu Nascimento: '))
idade = atual - nascimento
resto = 18 - idade
resto2 = idade - 18
if idade == 18: 
    print(f'Você Tem {idade} Anos! Você Deve Se Alistar Nesse Ano.')
elif idade < 18:
    print(f'Você Tem {idade} Anos! Ainda Faltam {resto} Anos Para Seu Alistamento.')
else:
    print(f'VocÊ Tem {idade} Anos! Fazem {resto2} Anos Que Seu Prazo Para Se Alistar Passou.')

#Recursos Utilizados:
#Funções: input(x1), print(x3)
#Variáveis: atual, nascimento, resto, resto2
#Operações: Subtração[-](x1)
#Métodos: today()
#Módulos: datetime
#Classes: date
#Atributos: year
#Estruturas Condicionais: if(x1), elif(x1), else(x1)
