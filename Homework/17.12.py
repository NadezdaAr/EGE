from itertools import permutations, repeat

graph = 'EA AH HB BF FG GE ED DG CA CH CF'.split()
matrix = '247 148 467 123 68 358 13 256'.split()
print(*range(1, 9))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)
#######################################################
from itertools import permutations

graph = 'HD DA AC CB BH HF FE EG GA GC'.split()
matrix = '258 17 56 68 138 347 26 145'.split()

print(*range(1,9))
for l in permutations('ABCDEFGH'):
    if all(str(l.index(i) + 1) in matrix[l.index(j)] for i, j in graph):
        print(*l)
##########################################################
from itertools import product, permutations

def f(x,y,z,w):
    return (z <= (not(y <= x))) or w

for x1, x2, x3, x4, x5, x6, x7 in product([0, 1], repeat=7):
    table = [(x1, 1, x2, x3,),
             (x4, x5, 0, 0),
             (x6, 0, 1, x7)]
    if len(set(table)) == len(table):
        for p in permutations('zxwy'):
            if [f(**dict(zip(p, t))) for t in table] == [0, 0, 0]:
                print(*p, sep='')
############################################################
from itertools import product, permutations

def f(z, x, w, y):
    return (x == (not y)) <= (not(w <= x)) or not z

for x1, x2, x3, x4, x5 in product([0,1], repeat=5):
    table = [(x1, 0, 1, 0),
             (0, x2, x3, 0),
             (x4, 1, 1, x5)]
    if len(set(table)) == len(table):
        for p in permutations('zxwy'):
            if [f(**dict(zip(p,t))) for t in table] == [0,0,0]:
                print(*p, sep='')
###########################################################
ans = []

for N in range(1, 10_000):
    R = f'{N:b}'
    a = str(R.count('1') % 2)
    R = R + a
    b = str(R.count('1') % 2)
    R = R + b
    R = int(R, 2)
    if R > 253:
        ans.append(N)
print(min(ans))
########################################################
from itertools import product
ans = []
for pos, val in enumerate(product(sorted('АКЦЕНТ'), repeat=5), start = 1):
    val = ''.join(val)
    if val[0] not in 'АЕК' and val.count('Ц') >= 2:
        if pos % 2 == 0:
            ans.append(pos)
print(min(ans))
########################################################
from itertools import product
from string import printable as alph
cnt = 0
for val in product(alph[:14], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('9') == 1 and val.count('b') + val.count('c') + val.count('d') <= 3:
        cnt += 1
print(cnt)
########################################################
num = 4**2022 - 6 * 4**522 + 5 * 64**510 - 3 * 2**330 - 100
cnt = 0
while num:
    if num % 8 == 7:
        cnt += 1
    num //= 8
print(cnt)