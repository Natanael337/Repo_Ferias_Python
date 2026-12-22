'''
Exercicío 17 - Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um 
triângulo retângulo e exiba sua hipotenusa. |
"Curso em Vídeo" - 21/12/2026
'''

from math import hypot
co = float(input('Informe o Comprimento do Cateto Oposto: '))
ca = float(input('Informe o Comprimento do Cateto Adjacente: '))
h = hypot(co,ca)
print(f'Se o Cateto Oposto do Triângulo Retângulo é {co} e o Cateto Adjacente é {ca}, sua Hipotenusa é {h:.2f}.')

#Recursos Utilizados:
#Funções: input(x2), print(x1), hypot(x1)
#Variáveis: co, ca, h
#Módulos: math
