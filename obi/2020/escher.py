# Escher
# OBI 2020 · Fase 1 · Júnior — https://neps.academy/br/exercise/892
# Tópico: Two Pointers

n = int(input())
sequencia = list(map(int, input().split()))

l = 0
r = n - 1

soma = sequencia[l] + sequencia[r]
pode = True
while l <= r:
    if sequencia[l] + sequencia[r] != soma:
        pode = False
    l += 1
    r -= 1

if pode:
    print('S')
else:
    print('N')
