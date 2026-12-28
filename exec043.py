'''
Exercicío 43 - Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu IMC e
exiba seu status de acordo com a seguinte regra: abaixo de 18.5 - Abaixo do Peso, entre 18.5 e 25 - Peso
Ideal, 25 até 30 - Sobrepeso, 30 até 40 - Obesidade, acima de 40 - Obesidade Mórbida.|
"Curso em Vídeo" - 28/12/2026
'''

peso = float(input('Digite o Seu Peso[Kg]: '))
altura = float(input('Digite a Sua Altura[m]: '))
imc = peso / (altura * altura)
if imc < 18.5:
    print(f'IMC: {imc:.2f} - Você Está Abaixo do Peso Ideal!')
elif imc >= 18.5 and imc < 25:
    print(f'IMC: {imc:.2f} - Você Está No Peso Ideal, Parabéns!')
elif imc >= 25 and imc < 30:
    print(f'IMC: {imc:.2f} - Você Está Com Sobrepeso!')
elif imc >= 30 and imc <= 40:
    print(f'IMC: {imc:.2f} - Você Está Com Obesidade!')
else:
    print(f'IMC: {imc:.2f} - Você Está Com Obesidade Mórbida!')

#Recursos Utilizados:
#Funções: input(x2), print(x5)
#Variáveis: peso, altura, imc
#Operações: Divisão[/](x1), Multiplicação[*](x1)
#Estruturas Condicionais: if(x1), elif(x3), else(x1)
