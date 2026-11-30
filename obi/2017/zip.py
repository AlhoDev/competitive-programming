# Zip
# OBI 2017 · Fase 3 · Júnior, Nível 1 — https://neps.academy/br/exercise/35
# Tópico: Implementação

a = int(input())
b = int(input())
c = int(input())
d = int(input())

lia = 0
carol = 0

if a == b:
    lia += 2*(a+b)
elif abs(a-b) == 1:
    lia += 3*(a+b)
else:
    lia += (a+b)

if c == d:
    carol += 2*(c+d)
elif abs(c-d) == 1:
    carol += 3*(c+d)
else:
    carol += (c+d)

if lia > carol:
    print('Lia')
elif lia == carol:
    print('empate')
else:
    print('Carolina')
