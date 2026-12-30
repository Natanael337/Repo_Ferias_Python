'''
Exercicío 54 - Crie um programa que leia o ano de nascimento de sete pessoas. No final exiba quantas
pessoas já atingigiram a maioridade e quantas ainda não atingiram.|
"Curso em Vídeo" - 29/12/2026
'''
from datetime import date
maioridade = 0
menoridade = 0
atual = date.today().year
for c in range (0, 7, 1):
    ano = int(input(f'Digite o Ano de Nascimento da {c + 1}° Pessoa: '))
    idade = atual - ano
    if idade >= 18:
        maioridade+=1
    else: 
        menoridade+=1

print(f'Ao Todo Foram Registrados {maioridade} Indivíduos Maiores de Idade e {menoridade} Indivíduos Menores de Idade.')

#Recursos Utilizados:
#Funções: input(x1), print(x1), today(x1) 
#Variáveis: maioridade, menoridade, atual, ano, idade
#Operações: Adição[+](x1)
#Módulos: datetime
#Classes: date
#Atributos: year
#Estruturas Condicionais: if(x1), else(x1)
#Estruturas de Repetição: for(x1)
