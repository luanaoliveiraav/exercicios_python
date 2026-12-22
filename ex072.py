extenso = 'zero', 'um', 'dois', 'três', 'quatro',\
    'cinco', 'seis', 'sete', 'oito', 'nove', 'dez',\
        'onze', 'doze', 'trese', 'quartoze', 'quinze',\
            'desesseis', 'desessete', 'desoito', 'desenove', 'vinte'

res = 0
while True:  
    num = int(input('Digite um número entre 0 e 20:  '))   
    if num >= 0 and num <= 20:
        indice = extenso[num]
        print(indice)     
    else:
        print('Opção invalida')
    
    res = str(input('Quer continuar? [s/n] ')).strip().upper()[0]
    if res != 'N' and res != 'S':
        print('Opção invalida')
        continue        
    if res == 'N':
        break
    
    
   