pairs = {')': '(', ']': '[', '}': '{'}
openings = set(pairs.values())

while True:
    exp = input('Escreva uma expressão numérica: ')
    stack = []
    is_valid = True

    for c in exp:
        if c in openings:
            stack.append(c)
        elif c in pairs:
            if not stack or stack[-1] != pairs[c]:
                is_valid = False
                break
            stack.pop()

    if stack:
        is_valid = False

    if is_valid:
        print('Expressão numérica correta.')
    else:
        print('Expressão numérica incorreta.')

    while True:
        raw = input('Deseja digitar outra expressão numérica? [S/N]: ').strip().upper()
        choice = raw[0] if raw else ''
        if choice in ('S', 'N'):
            break
        print('Opção inválida.')

    if choice == 'N':
        break
    