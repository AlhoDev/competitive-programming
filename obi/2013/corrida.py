# Corrida
# OBI 2013 — https://neps.academy/br/exercise/500
# Tópico: Implementação

ch1 = list(map(int, input().split()))
ch2 = list(map(int, input().split()))

tempo1 = ch1[1]/ch1[2]
tempo2 = ch2[1]/ch2[2]

if tempo1 < tempo2:
    print(ch1[0])
else:
    print(ch2[0])
