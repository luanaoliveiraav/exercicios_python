def area(largura, comprimento):
    a = largura * comprimento
    print(f'A área do terreno é de {a}m²')


l = (float(input('Largura do terreno: ')))
c = (float(input('Comprimento do terreno: ')))
if l >= 0:
    if c >= 0:
        area(l, c)

