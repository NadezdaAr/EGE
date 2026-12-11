from itertools import product, permutations

def f(x, y, z, w):
    return (x <= y) or not (w <=z)

table = [(1, 0, 0, 1),
         (0, 0, 0 , 1),
         (1, 0, 1, 1)]
if len(set(table)) == len(table):
    for p in permutations('zxwy'):
        if [f(**dict(zip(p, t))) for t in table] == [0, 0, 0]:
            print(*p, sep='')