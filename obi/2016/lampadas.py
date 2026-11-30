# Lâmpadas
# OBI 2016 · Fase 1 · Júnior — https://neps.academy/br/exercise/52
# Tópico: Simulação

n = int(input())
entradas = list(map(int, input().split()))
lampada1 = 0
lampada2 = 0

for interruptor in entradas:
    if interruptor == 1:

        lampada1 = 1 - lampada1
    elif interruptor == 2:

        lampada1 = 1 - lampada1
        lampada2 = 1 - lampada2

print(lampada1)
print(lampada2)
