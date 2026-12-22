'''
Exercicío 15 - Escreva um programa que pergunte o valor diário do alugel de um carro, a taxa por
quilômetros rodados, a quantidade de quilômetros percorridos e a quantidade de dias de alugel, ao final
calcule o valor a ser pago. |
"Curso em Vídeo" - 21/12/2026
'''

aluguel = float(input('Informe o Valor do Alugel Diário do Veículo: R$'))
taxa = float(input('Informe a Taxa por Quilômetro Rodado: R$'))
km = float(input('Informe a Quantidade de Quilômetros Percorridos: '))
qtd = int(input('Informe a Quantidade de Dias de Alugel do Veículo: '))
valor = (aluguel * qtd) + (taxa * km)
print(f'Valor do Aluguel: {aluguel} \nTaxa por Km Rodado: {taxa} \nQuantidade de Km Pecorridos: {km} \nQuantidade de Dias Alugados: {qtd} \nValor Final a Ser Pago: {valor}')


#Recursos Utilizados: 
#Funções: input(x4), print(x1)
#Variáveis: aluguel, taxa, km, qtd, valor
#Operações: Multiplicação[*](x2), Adição[+](x1)
