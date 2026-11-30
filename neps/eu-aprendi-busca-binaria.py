# Eu Aprendi Busca Binária
# Neps Academy — https://neps.academy/br/exercise/2758
# Tópico: Busca Binária

n = int(input())
vetor = list(map(int, input().split()))
q = int(input())

for i in range(q):
    num = int(input())
    l = 0
    r = len(vetor) - 1
    tem = False
    while l <= r:
        meio = (l+r) // 2
        if vetor[meio] == num:
            print(meio)
            tem = True
            break
        elif vetor[meio] > num:
            r = meio - 1
        else:
            l = meio + 1
    if not tem:
        print('X')
