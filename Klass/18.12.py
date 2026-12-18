from itertools import permutations

graph = 'АВ ВЕ ЕК КД ДБ БА БВ ГД ГК ГЕ'.split()
matrix = '457 346 24 123 167 257 156'.split()

print(*range(1, 9))
for line in permutations('АБВГДЕК'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j, in graph):
        print(*line)
##################################
from itertools import product, permutations

def f(z, x, w, y):
    return (x or y) and not(y == z) and not w

for x1, x2, x3, x4 in product([0,1], repeat=4):
    table = [(1, x1, 1, x2),
             (0, 1, x3, 0),
             (x4, 1, 1, 0)]
    if len(set(table)) == len(table):
        for p in permutations('zxwy'):
            if [f(**dict(zip(p, t))) for t in table] == [1, 1, 1]:
                print(*p, sep='')
#############################################
from itertools import product
ans = []
for pos, val in enumerate(product(sorted('ГРАНИТ'), repeat=6), start=1):
    if val[0] not in 'АИГ' and val.count('А') == 1:
        if pos % 2 != 0:
            ans.append(pos)
print(min(ans))
##########################################
from itertools import product
from string import printable as alph
cnt = 0
for val in product(alph[:7], repeat=5):
    if val[0] != '0' and val.count('6') == 1 and (val.count('2') * 2 + val.count('4') * 4 + val.count('6')* 6) < (val.count('1') + val.count('3')* 3 + val.count('5')*5):
        cnt +=1

print(cnt)
##########################################
from string import printable as alph
num = 1331**650 - 55*121**610 + 77 * 11**510 - 3 * 11**100 - 221 
cnt = 0
while num:
    if alph[num % 11] == 'a': cnt += 1
    num //= 11
print(cnt)