# Bactérias
# OBI 2024 · Fase 1 · Júnior — https://neps.academy/br/exercise/2712
# Tópico: Matemática

n = int(input())
fator = int(input())
mult = 1
cont = 1
while True:
    mult *= fator
    if mult > n:
        cont -= 1
        print(cont)
        break
    else:
        cont += 1
