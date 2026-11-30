# Alfabeto Alienígena
# OBI 2024 · Fase 2 · Júnior, Nível 1, Nível 2, Sênior — https://neps.academy/br/exercise/2792
# Tópico: Strings

n, k = map(int, input().split())
alfabeto = input()
mensagem = input()

flag = True
for i in range(k):
    if mensagem[i] not in alfabeto:
        flag = False
        break

if flag:
    print('S')
else:
    print('N')
