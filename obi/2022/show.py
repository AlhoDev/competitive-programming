# Show
# OBI 2022 · Fase 1 · Nível 1 — https://neps.academy/br/exercise/2069
# Tópico: Matriz

a, n, m = map(int, input().split())

k = 0
fil = 0
for i in range(n - 1, -1, -1):
    fileira = list(map(int, input().split()))
    k = 0
    for j in range(m - 1, -1, -1):
        if fileira[j] == 0:
            k += 1
        else:
            k = 0
        if k == a:
            fil = i + 1
            break

print(fil if fil != 0 else -1)
