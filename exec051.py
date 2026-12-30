'''
Exercicío 51 - Desenvolva um programa que leia o primeiro termo e a razão de uma PA. No final, exiba
os 10 primeiros termos dessa progressão.|
"Curso em Vídeo" - 29/12/2026
'''

primeiro = int(input('Digite o Primeiro Termo da PA: '))
razao = int(input('Informe a Razão da PA: '))
ultimo = primeiro + (10 - 1) * razao
for c in range (primeiro, ultimo, razao):
    print(f'{c}', end=' -> ')
print('FIM!')

#Recursos Utilizados:
#Funções: input(x2), print(x2)
#Variáveis: primeiro, razao, ultimo, c
#Operações: Adição[+](x1), Subtração[-](x1), Multiplicação[*](x1)
#Estruturas de Repetição: for(x1)
