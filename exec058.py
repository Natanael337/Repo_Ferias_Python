'''
Exercicío 58 - Melhore o jogo do Exericío 28 onde o computador vai pensar em um número entre 0 e 10 
aleatóriamente. Mas agora o jogador vai tentar adivinha até acertar, exibindo no final quantos palpites
foram necessários para vencer. |
"Curso em Vídeo" - 30/12/2026
'''

from random import randint

pensamento = randint(0, 10)
print('Estou Pensando em Um Número Entre 0 e 10...')
tentativa = int(input('Em Que Número Estou Pensando? '))
qtd = 1
while tentativa != pensamento:
    if tentativa > pensamento:
        print('Menor! Tente Mais uma Vez.')
        qtd+=1
        tentativa = int(input('Em Que Número Estou Pensando? '))
    if tentativa < pensamento:
        print('Maior! Tente Mais uma Vez.')
        qtd+=1
        tentativa = int(input('Em Que Número Estou Pensando? '))

print(f'Você Acertou Com {qtd} Tentativas, Parabéns!!!')

#Recursos Utilizados:
#Funções: input(x3), print(x4), randit(x1)
#Variáveis: pensamento, tentativa, qtd
#Módulos: random
#Estruturas Condicionais: if(x2)
#Estruturas de Repetição: while(x1)
