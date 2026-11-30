# Altura Mínima
# Neps Academy — https://neps.academy/br/exercise/2608
# Tópico: Implementação

n, alt = list(map(int, input().split()))
altmin = list(map(int, input().split()))

total = 0
for brinquedo in range(n):
    if alt >= altmin[brinquedo]:
        total+= 1

print(total)
