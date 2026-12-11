from itertools import product,  permutations

def f(z, x ,w, y):
    return w <= ((x <= z) <= y)

for x1, x2, x3, x4, x5, x6, x7 in product([0,1], repeat = 7):
    table = [(x1, x2, 0, 1),
             (x3, 0, 1, x4),
             (x5, x6, x7, 0)]
    if len(set(table)) == len(table):
        for p in permutations('zxwy'):
            if [f(**dict(zip(p, t))) for t in table] == [0, 0, 0]:
                print(*p, sep='')