from datetime import date
colaborador = dict()
colaborador['Nome'] = input('Nome: ').strip().title()
anon = int(input('Ano de Nascimento: '))
idade = date.today().year - anon
colaborador['Idade'] = idade
ctps = int(input('CTSP: ').strip() or 0)
if ctps == 0:
    print('-=-' * 30)
    for d, v in colaborador.items():
        print(f' {d}: {v}')
else:
    colaborador['CTSP'] = ctps
    colaborador['Ano de Contratação'] = int(input('Ano de Contratação: '))
    colaborador['Salário'] = float(input('Salário R$ '))
    
    print('-=-' * 30)
    for d, v in colaborador.items():
        print(f' {d}: {v}')
    tservico = (colaborador['Ano de Contratação'] + 30) - anon
    poridade = 61
    if tservico < poridade:
        colaborador['Idade de Aposentadoria'] = tservico
        print(f'O colaborador vai se aposentar por tempo de contribuição aos {tservico} anos')
    else:
        colaborador['Idade de Aposentadoria'] = poridade
        print(f'O colaborador vai se aposentar por idade aos {poridade} anos')



