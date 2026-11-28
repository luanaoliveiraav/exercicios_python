lista = []
while True:
    n = int(input('Digite um número: '))
    lista.append(n)
    res = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
    if res not in 'SN':
        res = str(input('Opção invalida. Digite Sim ou Não: ')).strip().upper()[0]
    if res == 'N':
        break
print(f'Foram digitados {len(lista)} valores, são eles {sorted(lista, reverse= True)} e o 5 aparece ao todo {lista.count(5)}.')
