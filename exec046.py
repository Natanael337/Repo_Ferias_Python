'''
Exercicío 46 - Faça um programa que exiba na tela uma contagem regressiva para o estouro de fogos de 
artiifício, indo de 10 até 0, com uma pausa de 1 segundo entre eles.|
"Curso em Vídeo" - 29/12/2026
'''

from time import sleep

c = 10

for c in range (10, 0, -1):
    print(c)
    sleep(1)

print('BUM! BUM! POOOW!')

#Recursos Utilizados:
#Funções: print(x1), sleep(x1)
#Variáveis: c
#Módulos: time
#Estruturas de Repetição: for(x1)
