'''
Exercicío 57 - Faça um programa que leia o sexo de uma pessoa, mas só aceite os valores M ou F. Caso o 
valor digitado seja diferente desses dois, peça a digitação novamente até o usuário digitar um valor
aceitável. |
"Curso em Vídeo" - 30/12/2026
'''

sexo = 'p'
while sexo not in ['M', 'F', 'm', 'f']:
    sexo = input(f'Informe o Seu Sexo[M/F]: ')
if sexo in ['M', 'm']:
    print(f'Sexo Masculino Registrado!')
else: 
    print(f'Sexo Feminino Registrado!')

#Recursos Utilizados:
#Funções: input(x1), print(x2)
#Variáveis: sexo
#Estruturas Condicionais: if(x1), else(x1)
#Estruturas de Repetição: while(x1)
