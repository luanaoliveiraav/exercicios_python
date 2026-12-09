alunos = []
nota = []
print('-=' * 40)
while True:
    nota.append(input('Nome do aluno: ').strip().upper())
    while True:
        n1 = float(input('Primeiro Bimestre: '))
        if 0 < n1 and 10 > n1:
            nota.append(n1)
            break
        else:
            print('Nota invalida')
    while True:
        n2 = float(input('Segundo Bimestre: '))
        if 0 <= n2 and 10 >= n2:
            nota.append(n2)
            break
        else:
            print('Nota inválida')    
    alunos.append(nota[:])
    nota.clear()    
    while True:
        cadastrar = input('Deseja continuar? [S/N] ').strip().upper()[:1]
        if cadastrar in ('S', 'N'):
            break
        print('Opção inválida')
            
    if cadastrar == 'N':
        break
print('-=' * 40)
while True:    
    while True:
        bol = input('Pesquisar Boletim: [S/N] ').strip().upper()[:1]
        if bol in ('S', 'N'):
            break
        print('Opção inválida')            
    if bol == 'N':
        break
    print('-=' * 40)
    boletim = input('Nome do aluno(a) ').strip().upper()
    for aluno in range(len(alunos)):
        if alunos[aluno][0] == boletim:
            m = (alunos[aluno][1] + alunos[aluno][2]) / 2
            print(alunos[aluno])
            print(f' A média é {m}')
        else:
            print('Aluno não encontrado')
print('-=' * 40)       
