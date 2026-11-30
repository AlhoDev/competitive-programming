# Cifra
# Neps Academy — https://neps.academy/br/exercise/2509
# Tópico: Strings

s = input().upper()
t = input().upper()

if len(s) != len(t):
    print('N')
else:
    difs = []
    for i in range(len(s)):
        dif = abs(ord(s[i]) - ord(t[i]))
        difs.append(dif)

    if len(set(difs)) == 1:
        print('S')
    else:
        print('N')
