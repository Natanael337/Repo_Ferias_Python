'''
Exercicío 48 - Faça um programa que calcule a soma entre todos os número ímpares que são múltiplos 
de três e que se encontram no intervalo de 1 até 500.|
"Curso em Vídeo" - 29/12/2026
'''

soma = 0
valores = 0
for c in range (1, 500, 2):
        if c % 3 == 0:
            valores+=1
            soma = soma + c
print(f'A Soma dos {valores} Valores é: {soma}')

#Recursos Utilizados:
#Funções: print(x1)
#Variáveis: soma, valores, c
#Operações: Adição[+](x1)
#Estruturas Condicionais: if(x1)
#Estruturas de Repetição: for(x1)
    
