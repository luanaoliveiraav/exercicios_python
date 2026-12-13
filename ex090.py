estudante = dict()
estudante['aluno'] = input('Aluno: ').strip().title()

while True:
    media = float(input('Média: '))
    if media >= 0 and media <= 10:
        estudante['media'] = media
        if estudante['media'] < 5: 
            estudante['sintuacao'] = 'Reprovado'
            print(f'O aluno {estudante["aluno"]} está Reprovado.')
        elif estudante['media'] < 7:
            estudante['sintuacao'] = 'Recuperação'
            print(f'O aluno {estudante["aluno"]} está de Recuperação.')
        else:
            estudante['sintuacao'] = 'Aprovado'
            print(f'O aluno {estudante["aluno"]} está Aprovado.')
        break
    print('Valor inválido.')
print(estudante)
