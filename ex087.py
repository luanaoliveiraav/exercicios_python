matriz = []
n = []
sp = scoluna = maior = 0
for _ in range(9):
    n.append(int(input('Digite um número: ')))
    if len(n) == 3:
        for c in n:
            if c % 2 == 0:
                sp = sp + c
        scoluna = scoluna + n[2]
        matriz.append(n[:])
        n.clear() 
maior = matriz[1][0]       
for l in matriz[1]:
    if maior < l:
        maior = l    
print(f'[{matriz[0][0]:^5}] [{matriz[0][1]:^5}] [{matriz[0][2]:^5}]')
print(f'[{matriz[1][0]:^5}] [{matriz[1][1]:^5}] [{matriz[1][2]:^5}]')   
print(f'[{matriz[2][0]:^5}] [{matriz[2][1]:^5}] [{matriz[2][2]:^5}]')
print(f'A soma dos números pares são: {sp}')
print(f'A soma da terceira coluna é: {scoluna}')
print(f'O maior número da segunda linha é: {maior}')
