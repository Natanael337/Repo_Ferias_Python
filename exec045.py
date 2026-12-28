'''
Exercicío 45 - Crie um programa que faça o computador jogar Jokenpô com você.|
"Curso em Vídeo" - 28/12/2026
'''

from random import randint
opcao = int(input('Vamos Jogar Jokenpô! \n [ 1 ] - PEDRA \n [ 2 ] - PAPEL \n [ 3 ] - TESOURA \nQual é a Sua Jogada: '))
opcao2 = randint(1,3)
if opcao == opcao2:
    jo = input('JO')
    ken = input('KEN')
    po = input('PÔ!!!')
    if opcao == 1:
        print(f'-=-=-=-=-=-=-=-=-=-= \nComputador Jogou: Pedra \nJogador Jogou: Pedra \n-=-=-=-=-=-=-=-=-=-= \nResultado: EMPATE!')
    if opcao == 2:
          print(f'-=-=-=-=-=-=-=-=-=-= \nComputador Jogou: Papel \nJogador Jogou: Papel \n-=-=-=-=-=-=-=-=-=-= \nResultado: EMPATE!')
    if opcao == 3:
          print(f'-=-=-=-=-=-=-=-=-=-= \nComputador Jogou: Tesoura \nJogador Jogou: Tesoura \n-=-=-=-=-=-=-=-=-=-= \nResultado: EMPATE!')
else: 
     jo = input('JO')
     ken = input('KEN')
     po = input('PÔ!!!')
     if opcao == 1 and opcao2 == 2:
         print(f'-=-=-=-=-=-=-=-=-=-= \nComputador Jogou: Papel \nJogador Jogou: Pedra \n-=-=-=-=-=-=-=-=-=-= \nResultado: VOCE PERDEU!')
     elif opcao == 1 and opcao2 == 3:
         print(f'-=-=-=-=-=-=-=-=-=-= \nComputador Jogou: Tesoura \nJogador Jogou: Pedra \n-=-=-=-=-=-=-=-=-=-= \nResultado: VOCE VENCEU!')
     elif opcao == 2 and opcao2 == 1:
           print(f'-=-=-=-=-=-=-=-=-=-= \nComputador Jogou: Pedra \nJogador Jogou: Papel \n-=-=-=-=-=-=-=-=-=-= \nResultado: VOCE VENCEU!')
     elif opcao == 2 and opcao2 == 3:
           print(f'-=-=-=-=-=-=-=-=-=-= \nComputador Jogou: Tesoura \nJogador Jogou: Papel \n-=-=-=-=-=-=-=-=-=-= \nResultado: VOCE PERDEU!')
     elif opcao == 3 and opcao2 == 1:
           print(f'-=-=-=-=-=-=-=-=-=-= \nComputador Jogou: Pedra \nJogador Jogou: Tesoura \n-=-=-=-=-=-=-=-=-=-= \nResultado: VOCE PERDEU!')
     elif opcao == 3 and opcao2 == 2:
           print(f'-=-=-=-=-=-=-=-=-=-= \nComputador Jogou: Papel \nJogador Jogou: Tesoura \n-=-=-=-=-=-=-=-=-=-= \nResultado: VOCE VENCEU!')
     else:
          print(f'ERRO! - OPÇÃO INVÁLIDA!')

#Recursos Utilizados:
#Funções: input(x4), print(x10), randit(x1)
#Variáveis: opcao, opcao2, jo, ken, po
#Módulos: random
#Estruturas Condicionais: if(x5), elif(x5), else(x2)
             
