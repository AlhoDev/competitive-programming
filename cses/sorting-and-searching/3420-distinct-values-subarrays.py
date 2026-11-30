# Distinct Values Subarrays
# CSES — https://cses.fi/problemset/task/3420
# Tópico: Sliding Window

n = int(input())
vetor = list(map(int, input().split()))
freq = {}

l = 0
resposta = 0

for r in range(n):
    if vetor[r] in freq:
        freq[vetor[r]] += 1
    else:
        freq[vetor[r]] = 1

    while freq[vetor[r]] > 1:
        freq[vetor[l]] -= 1
        l += 1

    resposta += r - l + 1

print(resposta)
