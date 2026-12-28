'''
Exercicío 44 - Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu
preço normal e condição de pagamento: á vista (dinheiro/cheque) - 10% de desconto, á vista no cartão -
5% de desconto, em até 2x no cartão - preço normal, 3x ou mais no cartão - 20% de juros.|
"Curso em Vídeo" - 28/12/2026
'''

print('=============== LOJAS TABAJARA ===============')
preco = float(input('Digite o Valor da Compra: R$'))
opcao = int(input('[ 1 ] - Á VISTA (Dinheiro/Cheque) \n[ 2 ] - Á VISTA (Cartão) \n[ 3 ] - PARCELADO EM ATÉ 2X (Cartão) \n[ 4 ] - PARCELADO EM 3X OU MAIS (Cartão) \nEscolha Uma Das Opções Acima: '))

if opcao == 1:
    desconto = preco * (10 / 100)
    valor = preco - desconto
    print(f'Valor da Compra: {preco:.2f} | Valor a Ser Pago: {valor:.2f}')
elif opcao == 2:
    desconto = preco * (5 / 100)
    valor = preco - desconto
    print(f'Valor da Compra: {preco:.2f} | Valor a Ser Pago: {valor:.2f}')
elif opcao == 3: 
    print(f'Valor da Compra: {preco:.2f} | Valor a Ser Pago: {preco:.2f}')
elif opcao == 4:
    aumento = preco * (20 / 100)
    valor = preco + aumento
    print(f'Valor da Compra: {preco:.2f} | Valor a Ser Pago: {valor:.2f}')
else:
    print('ERRO! - Opção Inválida.')

#Recursos Utilizados:
#Funções: input(x2), print(x6)
#Variáveis: preco, opcao, desconto, valor, aumento
#Operações: Multiplicação[*](x3), Divisão[/](x3), Subtração[-](x1), Adição[+](x1)
#Estruturas Condicionais: if(x1), elif(x3), else(x1)
