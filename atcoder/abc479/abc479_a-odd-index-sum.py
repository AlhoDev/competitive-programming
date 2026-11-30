# ABC479 A - Odd Index Sum
# AtCoder — https://atcoder.jp/contests/abc479/tasks/abc479_a
# Tópico: Implementação

n = int(input())
vetor = list(map(int, input().split()))
vetor.insert(0,0)
soma = 0
for i in range(len(vetor)):
    if i % 2 != 0:
        soma += vetor[i]

print(soma)
