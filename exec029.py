'''
Exercicío 29 - Escreva um programa que leia a velocidade de um carro, e se ela ultrapassar 80Km/h exiba
uma mensagem informando que o veículo foi multado. A multa deve custar R$7.00 para cada Km acima do 
calcule a multa e a exiba.|
"Curso em Vídeo" - 23/12/2026
'''

velocidade = float(input('Informe a Velocidade do Veículo[Km/h]: '))

if velocidade >= 80: 
    multa = (velocidade - 80) * 7
    print(f'\033[31mVOCÊ FOI MULTADO! Você excedeu o limite permitido que é de 80Km/h.\033[m \033[33m\nO Valor da Multa é de: {multa}!\033[m')
else:
    print('\033[33mSua Velocidade está Dentro do Limite Aceitável para a Sua Segurança. \nContinue Assim e Tenha um Bom Dia!\033[m')

#Recursos Utilizados:
#Funções: input(x1), print(x2)
#Variáveis: multa
#Operações: Multiplicação[*](x1)
#Estruturas Condicionais: if(x1), else(x1)
