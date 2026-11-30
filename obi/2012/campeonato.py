# Campeonato
# OBI 2012 · Fase 1 · Júnior — https://neps.academy/br/exercise/514
# Tópico: Implementação

cv,ce,cs,fv,fe,fs = input().split()
cv = int(cv)
fv = int(fv)
ce = int(ce)
fe = int(fe)
cs = int(cs)
fs = int(fs)
pontosCv = cv * 3 + (ce)
pontosfv = fv * 3 + (fe)

if pontosCv > pontosfv:
    print('C')
elif pontosCv < pontosfv:
    print('F')
else:
    if cs > fs:
        print('C')
    elif cs < fs:
        print('F')
    else:
        print('=')
