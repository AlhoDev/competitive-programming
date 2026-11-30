# Missing Number
# CSES — https://cses.fi/problemset/task/1083
# Tópico: Matemática

n = int(input())
vetor = list(map(int, input().split()))

full = [i for i in range(n+1)]

soma_full = sum(full)
soma_vetor = sum(vetor)
remaining = soma_full-soma_vetor
print(remaining)
