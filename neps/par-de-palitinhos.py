# Par de Palitinhos
# Neps Academy — https://neps.academy/br/exercise/2484
# Tópico: Implementação

n = int(input())

palitos = list(map(int, input().split()))
difs = list()

for palito in range(n-1):
        dif = abs(palitos[palito]-palitos[palito+1])
        difs.append(dif)
print(min(difs))
