from itertools import permutations, repeat

g = 'BE EF FA AD DB CE CB CA'.split()
m = '36 456 145 236 23 124'.split()

print(*range(1, 8))
for line in permutations('ABCDEF'):
    if all(str(line.index(i) + 1) in m[line.index(j)] for i, j, in g):
        print(*line)
##########################################33
from itertools import product, permutations

def f(w, x, y, z):
    return ((not z) and y and x and (not w)) or ((not z) and y and (not x) and (not w)) or (z and y and x and(not w))

for x1, x2, x3, x4, x5, x6, x7 in product([0,1], repeat=7):
    table = [(x1, 1, x2, x3),
             (x4, 0, 1, x5),
             (0, x6, 0, x7)]
    if len(set(table)) == len(table):
        for p in permutations('zxwy'):
            if [f(**dict(zip(p, t)))for t in table] == [1, 1, 1]:
                print(*p, sep='')
#################################
from itertools import product, permutations

def f(w, x, y, z):
    return ((x or y) <= z) or (y == w) or z

for x1, x2, x3, x4 in product([0,1], repeat=4):
    table = [(0, 1, x1, x2),
             (1, x3, 1, 0),
             (x4, 1, 1, 0)]
    if len(set(table)) == len(table):
        for p in permutations('zxwy'):
            if [f(**dict(zip(p, t)))for t in table] == [0, 0, 0]:
                print(*p, sep='')
##################################
from itertools import product
ans = []
for pos, val in enumerate(product(sorted('СИМВОЛ'), repeat=5), start=1):
    if val[0] not in 'ОС' and val.count('В') == 1 and val.count('С') <= 1:
        if pos % 2 != 0:
            ans.append(pos)
print(max(ans))
##############################3
from itertools import product
from string import printable as alph

cnt = 0
for num in product(alph[:12], repeat=5):
    num = ''.join(num)
    if num[0] != '0' and num.count('7') == 1 and num.count('9') + num.count('a') + num.count('b') <= 3: cnt += 1
print(cnt)