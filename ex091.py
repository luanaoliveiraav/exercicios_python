import random
ranque = dict()
ganhador = []
maior = 0
for n in range(1, 5):
    ranque[f'jogador{n}'] = random.randint(1, 6)
for j, v in ranque.items():
    if maior == v:
        ganhador.append(j)
    elif maior < v:
        maior = v
        ganhador.clear()
        ganhador.append(j)
print('-=' * 30)
for j, p in ranque.items():
    print(f' - {j} marcou {p}')
if len(ganhador) == 1:
    print(f'E o vencedor é {", ".join(ganhador)} com {maior} pontos')
else:
    print(f'E os vencedores são {", ".join(ganhador)} com {maior} pontos')
