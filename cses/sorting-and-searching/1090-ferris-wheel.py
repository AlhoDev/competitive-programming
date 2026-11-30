# Ferris Wheel
# CSES — https://cses.fi/problemset/task/1090
# Tópico: Two Pointers

n, x = map(int, input().split())
vetor = list(map(int, input().split()))

vetor.sort()

l = 0
r = len(vetor) - 1

k = 0
while l <= r:
    peso = vetor[l] + vetor[r]
    if peso > x:
        r -= 1
        k += 1
    else:
        k += 1
        l += 1 
        r -= 1

print(k)
