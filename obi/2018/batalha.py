# Batalha
# OBI 2018 · Fase 3 · Júnior, Nível 1 — https://neps.academy/br/exercise/362
# Tópico: Implementação

ataque_1 = int(input())
defesa_1 = int(input())
ataque_2 = int(input())
defesa_2 = int(input())

if defesa_1 != ataque_2:
    desmaiou_1 = True
elif defesa_1 == ataque_2:
    desmaiou_1 = False

if defesa_2 != ataque_1:
    desmaiou_2 = True
elif defesa_2 == ataque_1:
    desmaiou_2 = False

final = [desmaiou_1, desmaiou_2]

if all(final):
    print(-1)
elif not any(final):
    print(-1)
elif desmaiou_2 and not desmaiou_1:
    print(1)
else:
    print(2)
