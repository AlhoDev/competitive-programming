# Recorde
# OBI 2021 · Fase 2 · Júnior, Nível 1 — https://neps.academy/br/exercise/1720
# Tópico: Implementação

melhor_resultado = int(input())
recorde_mundial = int(input())
recorde_olimpico = int(input())

if melhor_resultado < recorde_mundial:
    print('RM')
else:
    print('*')

if melhor_resultado < recorde_olimpico:
    print('RO')
else:
    print('*')
