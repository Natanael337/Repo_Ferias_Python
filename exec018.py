'''
Exercicío 18 - Faça um programa que leia um ângulo qualquer e mostre na tela seu valor em radianos, 
e o valor do seno, cosseno e tangente desse ângulo. |
"Curso em Vídeo" - 21/12/2026
'''

from math import radians, cos, sin, tan
angulo = float(input('Digite um Ângulo: '))
rad = radians(angulo)
cosseno = cos(rad)
seno = sin(rad)
tangente = tan(rad)
print(f'O Ângulo Digitado foi {angulo}° \nSeu Valor em Radianos é {rad:.2f}rad \nSeu Cosseno é {cosseno:.2f} \nSeu Seno é {seno:.2f} \nSua Tângente é {tangente:.2f}')

#Recursos Utilizados: 
#Funções: input(x1), print(x1), radians(x1), cos(x1), sin(x1), tan(x1)
#Variáveis: angulo, rad, cosseno, seno, tangente
#Módulos: math
