from itertools import permutations

g  = 'BA AH HF FE EG CB CG CD DF'.split()
m = '47 458 67 125 246 35 138 27'.split()
print(*range(1, 10))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1 ) in m[line.index(j)] for i, j, in g):
        print(*line)
#####################################
from itertools import product, permutations

def f(x, z, w, y):
    return ((z <= x) <= (x == y)) or not w

for x1, x2, x3, x4, x5 in product([0,1], repeat= 5):
    table = [(x1, 0, 1, 0),
             (0, x2, x3, 0),
             (x4, 1, 1, x5)]
    if len(set(table)) == len(table):
        for p in permutations('zxwy'):
            if [f(**dict(zip(p, t))) for t in table] == [0, 0, 0]:
                print(*p, sep='')