'''
Exercicío 34 - Escreva um programa que pergunte o salário de um funcionário e calcule o valor do seu 
aumento. Salário Supeiores a R$1250.00 tem um aumento de 10%, inferiores ou iguais tem um aumento de
15%.|
"Curso em Vídeo" - 23/12/2026
'''

salario = float(input('Informe o Salário do Funcionário: R$'))
if salario > 1250:
    nsalario = salario + (salario * (10 / 100))
    print(f'Quem Ganhava R${salario} Passará a Ganhar R${nsalario:.2f}!')
else: 
    nsalario = salario + (salario * (15 / 100))
    print(f'Quem Ganhava R${salario} Passará a Ganhar R${nsalario:.2f}!')

#Recursos Utilizados:
#Funções: input(x1), print(x2)
#Variáveis: salario, nsalario
#Operações: Adição[+](x2), Multiplicação[*](x2), Divisão[/](x2)
#Estruturas Condicionais: if(x1), else(x1)
