while True:
    parenes = parendi = colchetesq = colchetdir = chaveequ = chavedir = 0
    exp = input('Escreva uma expressão númerica: ')
    for c in exp:
        if c == '(':
            parenes += 1
        elif c == ')':
            parendi += 1
        elif c == '[':
            colchetesq += 1
        elif c == ']':
            colchetdir += 1
        elif c == '{':
            chaveequ += 1
        elif c == '}':
            chavedir += 1
    if parenes != parendi:
        print('Expressão númerica incorreta:')
        continue
    elif colchetesq != colchetdir:
        print('Expressão númerica incorreta:')        
        continue
    elif chaveequ != chavedir:
        print('Expressão númerica incorreta:')        
        continue
    else:
        print('Expressão númerica correta.')
    nexp = input('Deseja digitar outra expressão númerica? [S/N]').strip().upper()[0]
    while nexp not in 'SN':
        print('Opção inválida.')
        nexp = input('Deseja digitar outra expressão númerica? [S/N]').strip().upper()[0]
    if nexp == 'S':
        continue
    elif nexp == 'N':
        break
