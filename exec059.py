'''
Exercicío 59 - Crie um programa que leia dois valores e exiba um menu com as opções: somar, multiplicar,
maior, novos números, sair do programa. Seu programa deverá realizar a operação solicitada em cada caso. |
"Curso em Vídeo" - 30/12/2026
'''

n1 = float(input('Digite o Primeiro Valor: '))
n2 = float(input('Digite o Segundo Valor: '))
opcao = 0
while opcao != 5:
    opcao = int(input('\n[ 1 ] SOMAR \n[ 2 ] MULTIPLICAR \n[ 3 ] MAIOR \n[ 4 ] ALTERAR VALORES \n[ 5 ] SAIR \nEscolha uma das Opções Acima: '))
    if opcao == 1:
        soma = n1 + n2
        print(f'\nA SOMA entre {n1} e {n2} é: {soma:.2f}')
    elif opcao == 2:
        multi = n1 * n2
        print(f'\nA MULTIPLICAÇÃO entre {n1} e {n2} é: {multi:.2f}')
    elif opcao == 3:
        if n1 > n2:
            print(f'\nDentre os Valores Digitados o MAIOR é: {n1}')
        elif n2 > n1:
             print(f'\nDentre os Valores Digitados o MAIOR é: {n2}')
        else:
            print('Os Valores SÃO IGUAIS!')
    elif opcao == 4:
        n1 = float(input('\nDigite o Novo Primeiro Valor: '))
        n2 = float(input('Digite o Novo Primeiro Valor: '))
    else:
        print('ERRO! - Opção Inválida!')

print(f'PROGRAMA ENCERRADO!')

#Recursos Utilizados:
#Funções: input(x5), print(x6)
#Variáveis: n1, n2, opcao, soma, multi
#Operações: Adição[+](x1), Multiplicação[*](x1)
#Estruturas Condicionais: if(x2), elif(x4), else(x2)
#Estruturas de Repetição: while(x1)
