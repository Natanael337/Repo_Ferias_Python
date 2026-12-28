'''
Exercicío 40 - Crie um programa que leia duas notas de um aluno e calcule sua média, mostrando uma 
mensagem no final, de acordo com a média antigida: média abaixo de 5.0 - Reprovado, média entre
5.0 e 6.9 - Recuperação, média 7.0 ou superior - Aprovado.|
"Curso em Vídeo" - 28/12/2026
'''

n1 = float(input('Digite a Primeira Nota: '))
n2 = float(input('Digite a Segunda Nota: '))
media = (n1 + n2) / 2

if media < 5.0:
    print(f'Média: {media:.2f} - Aluno Reprovado!')
elif media >= 5.0 and media < 7.0:
    print(f'Média: {media:.2f} - Aluno em Recuperação!')
else: 
    print(f'Média: {media:.2f} - Aluno Aprovado!')

#Recursos Utilizados:
#Funções: input(x2), print(x3)
#Variáveis: n1, n2, media
#Operações: Adição[+](x1), Divisão[/](x1)
#Estruturas Condicionais: if(x1), elif(x1), else(x1)
