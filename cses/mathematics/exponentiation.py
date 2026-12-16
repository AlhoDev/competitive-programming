n = int(input())

def power(a, b, m):
    res = 1
    while b > 0:
        if b % 2 == 1: res = (res * a) % m

        a = (a * a) % m
        if b % 2 == 1: b = (b-1)//2 
        else: b = b // 2

    return res

for _ in range(n):
    a, b = map(int, input().split())
    print(power(a, b, 10**9 + 7))