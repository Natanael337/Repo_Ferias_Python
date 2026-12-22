'''
Exercicío 13 - Faça um algoritmo que leia o salário de um funcionário e a porcentagem de aumento salarial e
mostre o novo salário com a porcentagem de aumento aplicada.|
"Curso em Vídeo" - 21/12/2026
'''

salario = float(input('Informe o Valor do Salário: R$'))
porcentagem = float(input('Informe a Porcentagem de Aumento Salarial: '))
aumento = salario * (porcentagem / 100)
valor = salario + aumento
print(f'O Salário do Funcionário era R${salario}, com {porcentagem}% de Aumento, o Aumento é de R${aumento} e o Novo Salário do Funcionário é de R${valor:.2f}.')

#Recursos Utilizados:
#Funções: input(x2), print(x1)
#Variáveis: salario, porcentagem, aumento, valor
#Operações: Multiplicação[*](x1), Divisão[/](x1), Soma[+](x1)
