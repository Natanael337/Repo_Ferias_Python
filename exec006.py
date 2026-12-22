'''
Exercicío 6 - Crie um algoritmo que leia um número e mostre o seu dobro, triplo e raiz quadrada. |
"Curso em Vídeo" - 18/12/2026
'''

numero = float(input('Digite um Número: '))
dobro = numero * 2
triplo = dobro + numero
raiz = numero ** 0.5
print(f'O Número Digitado foi {numero}, seu Dobro é {dobro}, seu Triplo é {triplo} e sua Raiz é {raiz:.2f}')

#Recursos Utilizados:
#Funções: input(x1), print(x1)
#Variáveis: numero, dobro, triplo, raiz
#Operações: Multiplicação[*](x1), Adição[+](x1), Potenciação[**](x1)
