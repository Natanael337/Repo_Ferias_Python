'''
Exercicío 42 - Refaça o Exercicío 35, acrescentando o recurso de exibir que tipo de triângulo será
formado: Equilatero - todos os lados iguais, Isóceles - dois lados iguais, Escaleno - todos os lados
diferentes.|
"Curso em Vídeo" - 28/12/2026
'''

s1 = float(input('Digite o Tamanho do Primeiro Segmento de Reta: '))
s2 = float(input('Digite o Tamanho do Segundo Segmento de Reta: '))
s3 = float(input('Digite o Tamanho do Terceiro Segmento de Reta: '))

if s1 > 0 and s2 > 0 and s3 > 0 and s1 < (s2 + s3) and s2 < (s1 + s3) and s3 < (s1 + s2):
    if s1 == s2 and s2 == s3:
        print(f'Os Segmentos Acima Formam um Triângulo Equilatero!')
    elif s1 != s2 and s2 != s3:
        print(f'Os Segmentos Acima Formam um Triângulo Escaleno!')
    else:
        print(f'Os Segmentos Acima Formam um Triângulo Isóceles!')
else:
    print('Os Segmentos Acima Não Podem Formar um Triângulo.')

#Recursos Utilizados:
#Funções: input(x3), print(x4)
#Variáveis: s1, s2, s3
#Estruturas Condicionais: if(x2), elif(x1), else(x2)
