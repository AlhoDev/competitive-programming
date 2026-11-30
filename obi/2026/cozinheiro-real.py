# Cozinheiro Real
# OBI 2026 · Fase 3 · Júnior — https://neps.academy/br/exercise/4242
# Tópico: Implementação

n = int(input())
habitantes = list(map(int, input().split()))

pure = []
sem_pure = []

for i in range(len(habitantes)):
    if habitantes[i] == 0:
        sem_pure.append(i+1)
    else:
        pure.append(i+1)

print(len(sem_pure))
print(*sem_pure)
print(len(pure))
print(*pure)
