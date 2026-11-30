# Zerinho ou Um
# Neps Academy — https://neps.academy/br/exercise/88
# Tópico: Implementação

a, b, c = map(int, input().split())

vencedor = None

if len(set([a,b,c])) == 1:
    print('*')
else:
    if a != b and b == c:
        print('A')
    elif b != a and a == c:
        print('B')
    else:
        print('C')
