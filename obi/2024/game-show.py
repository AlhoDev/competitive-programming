# Game Show
# OBI 2024 · Fase 2 · Nível 2 — https://neps.academy/br/exercise/3127
# Tópico: Árvore binária (heap indexing)

n = int(input())
inst = list(input().replace('', ' ').strip().split(' '))

sala = 1
for i in range(n):
    if inst[i] == 'E':
        sala = (2*sala)
    elif inst[i] == 'D':
        sala = (2*(sala)+1)
print(sala)
