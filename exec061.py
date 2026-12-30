'''
Exercicío 61 - Refaça o Exercício 51, lendo o primeiro termo e a razão de uma PA, exibindo os 10 primeiros
termos da progressão utilizando a estrutura de repetição while. |
"Curso em Vídeo" - 30/12/2026
'''

primeiro = int(input('Digite o Primeiro Termo da PA: '))
razao = int(input('Informe a Razão da PA: '))
ultimo = primeiro + (10 - 1) * razao
c = 0
while c != 10:
    print(f'{primeiro}', end=' -> ')
    primeiro = primeiro + razao
    c+=1
print('FIM!') 

#Recursos Utilizados:
#Funções: input(x2), print(x2)
#Variáveis: primeiro, razao, ultimo, c
#Operações: Adição[+](x1), Subtração[-](x1), Multiplicação[*](x1)
#Estruturas de Repetição: while(x1)
