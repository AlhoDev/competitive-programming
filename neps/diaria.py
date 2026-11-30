# Diária
# Neps Academy — https://neps.academy/br/exercise/1055
# Tópico: Soma de Prefixos

n = int(input())

precos = []
for _ in range(n):
    k, p = map(int, input().split())
    for _ in range(k):
        precos.append(p)

prefixos = [0] * (len(precos)+1)
for i in range(1, len(precos)+1):
    prefixos[i] = prefixos[i-1] + precos[i-1]

resultados = []
q = int(input())
for i in range(q):
    a, b = map(int, input().split())
    resultado = prefixos[b] - prefixos[a-1]
    resultados.append(resultado)

for valor in resultados:
    print(valor)
