'''
Exercicío 8 - Escreva um programa que leia um valor em metros e o exiba convertido em quilômetros,
hectômetros, decâmetros, decímetros, centímetros e milímetros. |
"Curso em Vídeo" - 18/12/2026
'''

m = float(input('Digite um Valor em Metros[m]: '))
km = m / 1000
hm = m / 100
dam = m / 10
dm = m * 10
cm = m * 100
mm = m * 1000
print(f'O Valor Digitado foi {m} m \nEm Quilômetros é {km} km \nEm Hectômetros é {hm} hm \nEm Decâmetros é {dam} dam \nEm Decímetros é {dm} dm \nEm Centímetros é {cm} cm \nEm Milímetros é {mm} mm')

#Recursos Utilizados:
#Funções: input(x1), print(x1)
#Variáveis: m, km, hm, dam, dm, cm, mm
#Operações: Divisão[/](x3), Multiplicação[*](x3)
