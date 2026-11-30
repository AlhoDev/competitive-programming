# Dentista
# OBI 2010 · Fase 2 · Júnior — https://neps.academy/br/exercise/248
# Tópico: Guloso (intervalos)

n = int(input())

horarios = []
for _ in range(n):
    ini, fim = map(int, input().split())
    horarios.append((fim, ini))

horarios.sort()

consulta = 0
k = 0
for fim, ini in horarios:
    if ini >= consulta:
        consulta = fim
        k += 1

print(k)
