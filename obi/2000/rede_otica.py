def find(x):
    raiz = x
    while pai[raiz] != raiz:
        raiz = pai[raiz]

    while pai[x] != raiz:
        prox = pai[x]
        pai[x] = raiz
        x = prox

    return raiz


def join(a, b):
    ra, rb = find(a), find(b)

    if ra == rb:
        return False

    if tam[ra] < tam[rb]:
        pai[ra] = rb
        tam[rb] += tam[ra]
    else:
        pai[rb] = ra
        tam[ra] += tam[rb]

    return True


j = 1
while True:
    partes = input().split()
    if not partes:          
        continue
    if partes[0] == '0':  
        break
    n, m = map(int, partes)
    pai = [i for i in range(n+1)]
    tam = [1] * (n+1)

    arestas = []
    for _ in range(m):
        x, y, w = map(int, input().split())
        arestas.append((w, x, y))
    arestas.sort()

    print(f"Teste {j}")
    usadas = 0
    for w, x, y in arestas:
        if join(x, y):
            print(min(x, y), max(x, y))
            usadas += 1
            if usadas == n - 1:
                break
    print()
    j += 1