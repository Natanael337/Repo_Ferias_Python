'''
Exercicío 31 - Desenvolva um programa que pergunte a distância de uma viagem em Km e calcule o preço da
passagem, cobrando R$0.50 por Km para viagens de até 200Km e R$0.45 para viagens mais longas.|
"Curso em Vídeo" - 23/12/2026
'''

distancia = float(input('Informe a Distância da Viagem em Quilômetros[Km]: '))

if distancia <= 200:
    passagem = distancia * 0.50
    print(f'A Distância da Sua Viagem é de {distancia}Km e o Valor da Passagem é R${passagem:.2f}.')
else:
    passagem = distancia * 0.45
    print(f'A Distância da Sua Viagem é de {distancia}Km e o Valor da Passagem é R${passagem:.2f}. \nPor Essa Ser uma Viagem Mais Longa Você Recebeu um Pequeno Desconto, Aproveite a Viagem!')

#Recursos Utilizados:
#Funções: input(x1), print(x2)
#Variáveis: passagem
#Operações: Multiplicação[*](x2)
#Estruturas Condicionais: if(x1), else(x1)
