'''
Exercicío 35 - Desenvolva um programa que leia o comprimento de três retas e diga ao usuário se elas 
podem ou não formar um triângulo.|
"Curso em Vídeo" - 23/12/2026
'''
s1 = float(input('Digite o Tamanho do Primeiro Segmento de Reta: '))
s2 = float(input('Digite o Tamanho do Segundo Segmento de Reta: '))
s3 = float(input('Digite o Tamanho do  Terceiro Segmento de Reta: '))

if s1 > 0 and s2 > 0 and s3 > 0 and s1 < (s2 + s3) and s2 < (s1 + s3) and s3 < (s1 + s2):
    print('Os Segmentos Acima Podem Formar um Triângulo!')
else:
    print('Os Segmentos Acima Não Podem Formar um Triângulo.')

#Recursos Utilizados:
#Funções: input(x3), print(x2)
#Variáveis: s1, s2, s3
#Estruturas Condicionais: if(x1), else(x1)
