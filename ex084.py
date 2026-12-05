entrada = list()
dados = list()
dadomais = list()
dadomenos = list()
total = totmais = totmenos = 0
while True:
    entrada.append(str(input('Nome: ')))
    entrada.append(float(input('Peso em kg: ')))
    dados.append(entrada[:])
    total +=1
    entrada.clear()    
    while True:
        novo = input('Deseja continuar? [S/N] ').strip().upper()[:1]        
        if novo in ('S', 'N'):
            break
        print('Opção inválida')
    if novo == 'N':
        break
for p in dados:
    if p[1] >= 100:
        dadomais.insert(totmais, p)
        totmais += 1
    elif p[1] <=70:
        dadomenos.insert(totmenos, p)
        totmenos += 1
print(f'Foram cadastradas {total} pessoas.')
print(f'As pessoas que pesam 100 kg ou mais são: {dadomais}')
print(f'As pessoas que pesam 70 kg ou menos são: {dadomenos}')
