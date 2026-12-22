'''
Exercicío 21 - Faça um programa em python que abra e reproduza um áudio de um arquivo MP3. |
"Curso em Vídeo" - 22/12/2026
'''

from pygame import mixer

mixer.init()
mixer.music.load('exec021.mp3')
input('Pressione Enter para Voltar no Tempo... ')
mixer.music.play()
print('Bem-Vindo de Volta!')
input()

#Recursos Utilizados:
#Funções: input(x2), print(x1)
#Métodos: .init(x1), .load(x1), .play(x1)
#Módulos: mixer
#Submódulos: music
#Bibliotecas: pygame
