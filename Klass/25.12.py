ans = []

for N in range(1, 10_000):
    R = f'{N:b}'
    if N % 3 == 0:
        R = R + R[-3:]
    else:
        O = (int(R) % 3 + 1) * 3
        T = f'{O:b}'
        R = R + T
    R = int(R, 2)
    if R <= 416:
        ans.append(R)
print(max(ans))
####################################
from itertools import permutations

g = 'АБ БД ДК КЕ ЕГ ГВ ВБ ВД ДЕ ЕВ'.split()
m = '27 1567 67 5 246 2357 1236'.split()
print(*range(1, 10))
for line in permutations('АБВГДЕК'):
    if all(str(line.index(i) + 1) in m[line.index(j)] for i, j, in g):
        print(*line)
###############################
from itertools import permutations, product

def f(z, x, w, y):
    return not((x <= w) <= (w == z)) and y

for x1, x2, x3, x4, x5 in product([0,1], repeat=5):
    table = [(x1, 0, 1, 0),
             (0, x2, x3, 0),
             (x4, 1, 1, x5)]
    if len(set(table)) == len(table):
        for p in permutations('zxwy'):
            if [f(**dict(zip(p, t))) for t in table] == [1, 1, 1]:
                print(*p, sep='')
##################################
num =  4 * 25**2022 - 2 * 5**2000 + 125**1011 - 3 * 5**100 - 660
cnt = 0
while num:
    if num % 5 == 4: cnt += 1
    num //= 5
print(cnt)
################################
from string import printable as alph

for x in alph[:15]:
    num1 = int(f'97968{x}13', 15)
    num2 = int(f'7{x}213', 15)
    num = num1 + num2
    if num % 14 == 0:
        print(num // 14)
##################################
for x in range(1, 2401):
    num = 7 * 9**210 + 6 * 9**110 - x
    cnt = 0
    while num:
        if num % 9 == 0: cnt += 1
        num //= 9
    if cnt == 100:
        print(x)