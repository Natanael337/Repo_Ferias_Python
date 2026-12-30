'''
Exercicío 55 - Faça um programa que leia o peso de cinco pessoas e no final exiba qual foi o maior e menor
peso lidos.|
"Curso em Vídeo" - 30/12/2026
'''
menor = 9999
maior = -9999
for c in range (0, 5, 1):
    peso = float(input(f'Digite o Peso da {c + 1}° Pessoa: '))
    if peso >= maior:
        maior = peso
    if peso <= menor:
        menor = peso
print(f'O Maior Peso Lido Foi: {maior:.2f} \nO Menor Peso Lido Foi: {menor:.2f}')

#Recursos Utilizados:
#Funções: input(x1), print(x1)
#Variáveis: menor, maior, peso
#Operações: Adiçã[+](x1)
#Estruturas Condicionais: if(x2)
#Estruturas de Repetição: for(x1)
