from itertools import product,  permutations

def f(z, x ,w, y):
    return (x and not z and not w) or (x and not z and y)

for x1, x2, x3, x4, x5, x6, x7 in product([0,1], repeat = 7):
    table = [(1, x1, x2, x3),
             (0, x4, 1, x5),
             (x6, x7, 0, 0)]
    if len(set(table)) == len(table):
        for p in permutations('zxwy'):
            if [f(**dict(zip(p, t))) for t in table] == [1, 1, 1]:
                print(*p, sep='')