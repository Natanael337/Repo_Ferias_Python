'''
Exercicío 38 - Escreva um programa que leia dois números inteiros e compare-os mostrando na tela 
uma mensagem: "o primeiro valor é maior", "o segundo valor é maior" ou "não existe maior valor, os dois
são iguais".|
"Curso em Vídeo" - 23/12/2026
'''

n1 = float(input('Digite o Primeiro Valor: '))
n2 = float(input('Digite o Segundo Valor: '))
if n1 > n2:
    maior = n1
    print(f'O Maior Valor é: {n1}!')
elif n2 > n1:
    maior = n1
    print(f'O Maior Valor é: {n2}!')
else: 
    print('Os Valores São Iguais!')

#Recursos Utilizados:
#Funções: input(x2), print(x3)
#Variáveis: n1, n2, maior
#Estruturas Condicionais: if(x1), elif(x2), else(x1)
