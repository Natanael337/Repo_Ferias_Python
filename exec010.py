'''
Exercicío 10 - Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre o valor 
convertido em dólares. |
"Curso em Vídeo" - 21/12/2026
'''

carteira = float(input('Quanto Você Tem na Carteira? R$'))
dolares = carteira * 0.18
print(f'Você tem R${carteira} Reais na Carteira, isso Equivale a US${dolares:.2f} Dólares!')

#Recursos Utilizados:
#Funções: input(x1), print(x1)
#Variáveis: carteira, dolares
#Operações: Multiplicação[*](x1)
