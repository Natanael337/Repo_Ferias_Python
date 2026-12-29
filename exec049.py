'''
Exercicío 49 - Refaça o Desafio 9, exibindo a tabuada de um número que o usuário escolher, mas agora
utilizando um laço de repetição do tipo for.|
"Curso em Vídeo" - 29/12/2026
'''

n = int(input('Digite um Número Inteiro e Veja Sua Tabuada a Seguir: '))
print('-' * 15)
for c in range (0, 10, 1):
    resultado = n * (c + 1)
    print(f'{n} x {c + 1} = {resultado}')
print('-' * 15)

#Recursos Utilizados:
#Funções: input(x1), print(x3)
#Variáveis: n, c, resultado
#Operações: Multiplicação[*](x3), Soma[+](x2)
#Estruturas de Repetição: for(x1)
