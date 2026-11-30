# Escadinha
# OBI 2018 · Fase 1 · Nível 1 — https://neps.academy/br/exercise/165
# Tópico: Sequências

n = int(input())
seq = list(map(int, input().split()))

if n <= 2:
    print(1)
else:
    supplies = list()
    supply = [seq[0], seq[1]]
    prev_diff = seq[0] - seq[1]

    for i in range(1, n-1):
        diff = seq[i] - seq[i+1]
        if diff == prev_diff:
            supply.append(seq[i+1])
        else:
            supplies.append(supply.copy())
            supply = [seq[i], seq[i+1]]
            prev_diff = diff

    supplies.append(supply)
    print(len(supplies))
