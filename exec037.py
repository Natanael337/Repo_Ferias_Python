'''
Exercicío 37 - Escreva um programa que leia um número inteiro qualquer e peça para o usuário escolher 
qual será a base de conversão: 1 para binário, 2 para octal e 3 para hexadecimal.|
"Curso em Vídeo" - 23/12/2026
'''

numero = int(input('Digite um Número Inteiro: '))
opcao = int(input('Digite [1] para Converter para Binário \nDigite [2] para Converter para Octal \nDigite [3] para Converter para Hexadecimal \nEscolha uma das Opções Acima: '))

if opcao == 1:
    binario = bin(numero)
    print(f'O Número {numero} Convertido Para Binário é: {binario[2:]}.')
elif opcao == 2:
    octal = oct(numero)
    print(f'O Número {numero} Convertido Para Octal é: {octal[2:]}.')
elif opcao == 3:
    hexadecimal = hex(numero)
    print(f'O Número {numero} Convertido Para Hexadecimal é: {hexadecimal[2:]}.')
else:
    print('Erro! Opção Indisponível.')

#Recursos Utilizados:
#Funções: input(x2), print(x4), bin(x1), oct(x1), hex(x1)
#Variáveis: numero, opcao, binario, octal, hexadecimal
#Estruturas Condicionais: if(x1), elif(x2), else(x1)
