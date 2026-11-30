# Telefone
# OBI 2008 · Fase 1 · Júnior, Nível 1, Nível 2 — https://neps.academy/br/exercise/235
# Tópico: Strings

telefone = map(str,input())

telefonefinal = ''

for char in telefone:
    if char.isalpha():
        if char in 'abcABC':
            char = '2'
        elif char in 'defDEF':
            char = '3'
        elif char in 'ghiGHI':
            char = '4'
        elif char in 'jklJKL':
            char = '5'
        elif char in 'mnoMNO':
            char = '6'
        elif char in 'pqrsPQRS':
            char = '7'
        elif char in 'tuvTUV':
            char = '8'
        elif char in 'wxyzWXYZ':
            char = '9'

    telefonefinal += char

print(telefonefinal)
