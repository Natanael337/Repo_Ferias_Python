'''
Exercicío 12 - Faça um algoritmo que leia o preço de um produto e a porcentagem de um desconto e mostre
o novo preço com o desconto aplicado. |
"Curso em Vídeo" - 21/12/2026
'''

preco = float(input('Digite o Valor do Produto: R$'))
desconto = float(input('Digite a Porcentagem de Desconto: '))
valor = preco * (desconto / 100)
preco_final = preco - valor
print(f'O Desconto de {desconto}% Aplicado no Produto de R${preco} Reais Equivale a R${valor} Reais de Desconto, com o Valor Final a Ser Pago de R${preco_final} Reais.')

#Recursos Utilizados:
#Funções: input(x2), print(x1)
#Variáveis: preco, desconto, valor, preco_final
#Operações: Multiplicação[*](x1), Divisão[/](x1), Subtração[-](x1)
