# Rede Social
# OBI 2020 · Fase 3 · Nível 1, Nível 2 — https://neps.academy/br/exercise/1104
# Tópico: Ordenação / Guloso

n = int(input())
vetor = []
for i in range(n):
    vetor.append(int(input()))
vetor.sort(reverse=True)

msg = 1
for i in range(n):
    if vetor[i] >= msg:
        msg += 1
    else:
        print(msg-1)
        break
