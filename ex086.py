matriz = []
n = []
for m in range(9):
    n.append(int(input('Digite um número: ')))    
    if len(n) == 3:
        matriz.append(n[:])
        n.clear()
        tot = 0    
print(f'[{matriz[0][0]:^5}] [{matriz[0][1]:^5}] [{matriz[0][2]:^5}]')
print(f'[{matriz[1][0]:^5}] [{matriz[1][1]:^5}] [{matriz[1][2]:^5}]')   
print(f'[{matriz[2][0]:^5}] [{matriz[2][1]:^5}] [{matriz[2][2]:^5}]')
