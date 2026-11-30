# Subsequência
# OBI 2023 · Fase 1 · Nível 1, Sênior — https://neps.academy/br/exercise/2320
# Tópico: Two Pointers

a, b = map(int, input().split())

sa = list(map(int, input().split()))
sb = list(map(int, input().split()))

j = 0
for i in range(len(sa)):
    if j < len(sb) and sa[i] == sb[j]:
        j += 1

if j == len(sb):
    print('S')
else:
    print('N')
