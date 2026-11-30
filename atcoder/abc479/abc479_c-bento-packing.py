# ABC479 C - Bento Packing
# AtCoder — https://atcoder.jp/contests/abc479/tasks/abc479_c
# Tópico: Backtracking (pega/não pega)

n, w = map(int, input().split())

pairs = []
for _ in range(n):
    a, b = map(int, input().split())
    pairs.append((a, b))

recorde = 0


pilha = [(0, 0, 0)]

while pilha:
    i, soma, peso = pilha.pop()

    if peso <= w:
        if i == n:
            if soma > recorde:
                recorde = soma
        else:

            a, b = pairs[i]
            
            pilha.append((i + 1, soma, peso))
            
            pilha.append((i + 1, soma + a, peso + b))

print(recorde)
