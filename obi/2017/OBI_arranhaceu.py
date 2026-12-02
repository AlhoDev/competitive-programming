n, q = map(int, input().split())
andares = list(map(int, input().split()))

bit = [0] * (n+1)

def soma(k):
    total = 0
    while k > 0:
        total += bit[k]
        k -= k & -k
    return total

def mudanca(k, p):
    while k <= n:
        bit[k] += p
        k += k & -k

for i in range(1, n+1):
    mudanca(i, andares[i-1])

for _ in range(q):
    entrada = list(map(int, input().split()))
    if entrada[0] == 1:
        x = entrada[1]
        print(soma(x))
    else:
        k = entrada[1]
        p = entrada[2]
        diff = p - andares[k-1]
        mudanca(k, diff)
        andares[k-1] = p

