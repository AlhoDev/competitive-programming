# Aviões de Papel
# OBI 2009 · Fase 1 · Júnior, Nível 1 — https://neps.academy/br/exercise/553
# Tópico: Matemática

competidores,qntfolhas,qntreceber = map(int, input().split())

total = competidores*qntreceber
if total > qntfolhas:
    print('N')
else:
    print('S')
