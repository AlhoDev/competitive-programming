# Repetitions
# CSES — https://cses.fi/problemset/task/1069
# Tópico: Strings

string = input()

maior = []

k = 1
maior.append(k)
for i in range(len(string)-1):
    if string[i] == string[i+1]:
            k += 1
    else:
          k = 1
    maior.append(k)


print(max(maior))
