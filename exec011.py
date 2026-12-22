'''
Exercicío 11 - Faça um programa que leia a largura e a altura de uma aprede em metros. Calcule a sua área
e a quantidade de tinta necessária para pintá-la. (Cada litro de tinta, pinta uma área de 2m²)|
"Curso em Vídeo" - 21/12/2026
'''

largura = float(input('Informe a Largura da Parede em Metros[m]: '))
altura = float(input('Informe a Altura da Parede em Metros[m]: '))
area = altura * largura
litros = area / 2
print(f'Sua Parede tem a Dimensão de {largura}x{altura} e uma Área de {area}m² Metros Quadrados! Serão Necessários {litros}l Litros de Tinta para Pintar essa Parede.')

#Recursos Utilizados:
#Funções: input(x2), print(x1)
#Variáveis: largura, altura, area, litros
#Operações: Multiplicação[*](x1), Divisão[/](x1)
