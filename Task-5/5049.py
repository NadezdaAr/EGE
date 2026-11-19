from string import printable as alph

def convert(num, sys):
    res = ''
    while num:
        res += alph[num % sys]
        num //= sys
    return res[::-1] if res else '0'

ans = []

for N in range(9, 10):
    R = convert(N, 3)
    if N % 3 == 0:
        R = R + R[-2:]
    else:
        M = sum(map(int, R)) * 2
        T = convert(M, 3)
        R = R + T
    R = int(R, 3)
    if R > 520:
        ans.append(R)

print(ans)
