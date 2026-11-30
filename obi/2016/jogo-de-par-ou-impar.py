# Jogo de Par ou Impar
# OBI 2016 · Fase 1 · Júnior — https://neps.academy/br/exercise/51
# Tópico: Matemática

p = int(input())

d1 = int(input())
d2 = int(input())

soma = d1+d2
if p == 0 and soma % 2 == 0:
    print(0)
elif p == 0 and soma % 2 != 0:
    print(1)
elif p == 1 and soma % 2 == 0:
    print(1)
elif p == 1 and soma % 2 != 0:
    print(0)
