# Xadrez
# OBI 2018 · Fase 1 · Nível 1 — https://neps.academy/br/exercise/164
# Tópico: Matemática

L = int(input())
C = int(input())

if C % 2 == 0:
    if L % 2 == 0:
        print(1)
    else:
        print(0)
else:
    if L % 2 == 0:
        print(0)
    else:
        print(1)
