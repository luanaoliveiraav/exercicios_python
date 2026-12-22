dados = dict()
times = list()

print('-=' * 30)
while True:
    dados.clear()
    dados['nome'] = input('Nome do jogador: ').strip().title()
    dados['partidas'] = int(input(f'Quantidades de  partidas que {dados["nome"]} jogou no último campeonato: '))
    dados['gols'] = []
    for p in range(0, dados['partidas']):
        dados['gols'].append(int(input(f'   Quantidades de gols na {p  + 1}° partida: ')))
    dados['total'] = sum(dados['gols'])
    times.append(dados.copy())
    while True:
        cadastro = input('Deseja continuar? [S/N] ').strip().upper()[:1]
        if cadastro in ('S', 'N'):
            break
        print('ERRO! Digite apenas "Sim" ou "Não"')
    if cadastro == 'N':
        break

print('-=' * 30)

print(f'{"N°":<4}{"Nome":<15}{"Gols":<20}{"Total":<8}')
for j in range(len(times)):
    print(f'{j:<4}{times[j]["nome"]:<15}{str(times[j]["gols"]):<20}{times[j]["total"]:<8}')
print('--' * 40)
while True:    
    levan = int(input('Deseja mostrar dados de qual jogador? '))
    if levan < 0 or levan >= len(times):
        print('Digite uma opção válida.')
        continue        
    
    print(f'LEVANTAMENTO DO JOGADOR {times[levan]["nome"]}')
    for p in range(len(times[levan]["gols"])):
        print(f'Na partida {p+1}° o jogador fez {times[levan]["gols"][p]} ')
    while True:
        rep = input('Deseja continuar? [S/N] ').strip().upper()[:1]
        if rep in ('S', 'N'):
            break
        print('ERRO! Digite apenas "Sim" ou "Não"')
    if rep == 'N':
        break
