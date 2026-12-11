from itertools import product,  permutations

def f(z, x ,w, y):
    return (w == z) or not(y <= w) or not x

for x1, x2, x3, x4, x5 in product([0,1], repeat = 5):
    table = [(0, 0, 1, x1),
             (x2, 1, 1, x3),
             (0, x4, x5, 0)]
    if len(set(table)) == len(table):
        for p in permutations('zxwy'):
            if [f(**dict(zip(p, t))) for t in table] == [0, 0, 0]:
                print(*p, sep='')