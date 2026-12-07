import random
from time import sleep
mega = []
print('-=' * 40)
jogadas = int(input('Quantos jogos deseja fazer: '))
for _ in range(jogadas):
    j = random.sample(range(1, 61), 6)
    j.sort()
    mega.append(j)    
for i, jogo in enumerate(mega, 1):    
    print(f'O {i}° jogo é: {jogo}')
    sleep(1)
print('-=' * 40)
