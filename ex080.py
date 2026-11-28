lista = []
for c in range(0,5):            
    valor = int(input('Digite um número: '))
    for pos, n in enumerate(lista):        
        if n > valor:
            lista.insert(pos, valor)
            break
    else:
        lista.append(valor)    
print(lista)
