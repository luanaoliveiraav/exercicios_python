n = [[],[]]
for num in range(0,7):
    numero = int(input(f'Digite {num}°número: '))    
    if numero%2 == 0:        
        n[0].append(numero)
    else:
        n[1].append(numero)
n[0].sort()
n[1].sort()
print(f'Os números pares são: [{n[0]}] e os números ímpares são [{n[1]}].')
