from string import printable as alph

ans = []
for N in range(1, 10_000):
    R = f'{N:o}'
    if R.count('2') + R.count('4') + R.count('6') % 2 != 0:
        R = R[-3:] + '46'
    else:
        T = N % 8 * 5
        R = f'{T:o}' + R
    R = int(R, 8)
    if N in (12, 777):
        print(R)
    if R == N:
        ans.append(N)

print(min(ans))
# разобраттся с условием в 6 сткроке чтобы получить 16

##################################
ans = []
def convert(num,sys):
    res = ''
    while num:
        res += str(num % sys)
        num //= sys
    return res[::-1] if res else '0'

for N in range(1, 10_000):
    R = convert(N, 3)
    if N % 3 == 0:
        R = R + R[-2:]
    else:
        T = (R.count('1') + R.count('2')) * 2
        R = R + str(convert(T, 3))
    R = int(R, 3)
    if N in (8, 9):
        print(R)
    if R % 2 != 0 and R > 520:
        ans.append(R)

