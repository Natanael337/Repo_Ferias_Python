'''
Exercicío 53 - Crie um programa que leia uma frase qualquer e diga se ela é um palíndromo,
desconsiderando os espaços.|
"Curso em Vídeo" - 29/12/2026(
'''

frase = input('Digite Qualquer Texto: ')
frase = frase.replace(' ','')
frase = frase.upper()
qtd = len(frase)
palindromo = True
print(f'O Inverso de {frase} é: ', end='')
for c in range (0, qtd , 1):
    inverso = frase[-(c + 1)]
    print(f'{inverso}', end='')

    if frase[c] != frase[-(c + 1)]:
        palindromo = False

if palindromo:
    print('\nA Frase Digitada é um Palíndromo!')
else:
    print('\nA Frase Digitada Não é um Palíndromo!')

#Recursos Utilizados:
#Funções: input(x1), print(x4), len(x1)
#Variáveis: frase, qtd, palindromo, c, inverso
#Operações: Adição[+](x2)
#Métodos: .replace(x1), .upper(x1)
#Estruturas Condicionais: if(x2), else(x1)
#Estruturas de Repetição: for(x1)

    
