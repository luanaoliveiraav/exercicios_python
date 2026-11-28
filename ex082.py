num = []
par = []
impar = []

while True:
    n = int(input('Digite um valor: '))
    num.append(n)
    res = input('Deseja continuar? [S/N] ').strip().upper()[0]
    if res not in 'SN':
        res = input('Opção inválida. Digite Sim ou Não: ')
    if res == 'N':
        break
for c in num:
    valor = c % 2
    if valor == 0:
        par.append(c)
    else:
        impar.append(c)
print(f'A lista geral: {num}')
print(f'A lista de pares: {par}')
print(f'A lista de impar: {impar}')
