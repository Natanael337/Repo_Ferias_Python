'''
Exercicío 36 - Escreva um programa para aprovar um empréstimo bancário para a compra de uma casa.
Pergunte o valor da casa, o salário do comprador e em quantos anos ele vai pagar. A prestação mental não
pode exceder 30% do salário ou então ou empréstimo será negado. |
"Curso em Vídeo" - 23/12/2026
'''

casa = float(input('Digite o Valor da Casa: R$'))
salario = float(input('Informe o Salário do Comprador: R$'))
anos = int(input('Informe em Quantos Anos o Valor Será Pago: '))
valor = (casa / anos) / 12
if valor > (salario * (30 / 100)):
    print(f'Para Pagar uma Casa de R${casa} em {anos} Anos a Prestação Mensal será de R${valor:.2f}. \nEmpréstimo Negado! Pois o Valor da Prestação está Acima de 30% do Valor do Salário do Comprador.')
else:
    print(f'Para Pagar uma Casa de R${casa} em {anos} Anos a Prestação Mensal será de R${valor:.2f}. \nEmpréstimo Aprovado!')

#Recursos Utilizados:
#Funções: input(x3), print(x1)
#Variáveis: casa, salario, anos, valor
#Operações: Divisão[/](x2)
#Estruturas Condicionais: if(x1), else(x1)
