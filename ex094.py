dados = {}
basededados = []
mulheres = []
maiores = []
soma = 0
while True:
    dados['nome'] = (str(input('Nome: ')).strip().title())
    while True:
        sexo = (str(input('Sexo: ' \
        '[ M ] Masculino' \
        '[ F ] Feminino ')).strip().upper()[:1])
        if sexo in ('M', 'F'):
            break
        print('Opição inválida!')
    
    dados['sexo'] = sexo
    dados['idade'] = (int(input('Idade: ')))
    basededados.append(dados.copy())
    dados.clear()
    while True:
        r = input('Deseja continuar? ').strip().upper()[:1]
        if r in ('N', 'S'):
            break
        print('Opição inválida!')
    if r == 'N':
        break
for k in range(0, len(basededados)):
    soma += basededados[k]['idade']    
    if basededados[k]['sexo'] == 'F':
        mulheres.append(basededados[k]['nome'][:])
comp = len(basededados)
for p in range(0, comp):
    media = soma / comp
    if basededados[p]['idade'] > media:
        maiores.append(basededados[p]['nome'][:])
print('-=' * 30)
print(f' Foram cadastrados ao todo : {len(basededados)} pessoas')
print(f' A média da idades das pessoas cadastradas é de {media}')
print(f'Foram cadastradas {len(mulheres)} mulheres:')
for m in mulheres:
    print(f' {m}')
print(f'Foram cadastradas ao todo {len(maiores)} pessoas acima da média:')
for p in maiores:
    print(f'{p}')
