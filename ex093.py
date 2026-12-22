dados = dict()
print('-=' * 30)
dados['nome'] = input('Nome do jogador: ').strip().title()
dados['partidas'] = int(input(f'Quantidades de  partidas que {dados["nome"]} jogou no último campeonato: '))
dados['gols'] = []
for p in range(0, dados['partidas']):
    dados['gols'].append(int(input(f'   Quantidades de gols na {p  + 1}° partida: ')))
print('-=' * 30)
soma = 0
for c in dados['gols']:
    soma += c
dados['total'] = soma
for campo, j in dados.items():
    print(f' O campo {campo} tem valor {j}')
print('-=' * 30)
if len(dados['gols']) == 1:
    print(f' O jogador {dados["nome"]} jogou {dados["partidas"]} partida')
else:
    print(f' O jogador {dados["nome"]} jogou {dados["partidas"]} partidas')
for i, j in enumerate(dados['gols'], 1):
    if j == 1:
        print(f'  => Na {i}° partida ele fez {j} gol. ')
    else:
        print(f'  => Na {i}° partida ele fez {j} gols. ')
