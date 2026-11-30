# Toupeira
# OBI 2023 · Fase 1 · Nível 2, Sênior — https://neps.academy/br/exercise/2323
# Tópico: Grafos

s, t = map(int, input().split())

adj = []

for _ in range(s+1):
    adj.append(set())

for _ in range(t):
    a, b = map(int, input().split())
    adj[a].add(b)
    adj[b].add(a)

number_of_paths = int(input())

contador = 0

for _ in range(number_of_paths):
    entrada = list(map(int, input().split()))
    tamanho = entrada[0]
    passeio = entrada[1:]
    possivel = True
    for j in range(tamanho-1):
        if passeio[j] not in adj[passeio[j+1]]:
            possivel = False
    if possivel:
        contador += 1

print(contador)
