from itertools import permutations

graph = 'AB BH HF FD DC CE EA AH GF GE GC'.split()
matrix = '567 348 278 27 168 15 134 235'.split()

print(*range(1,10))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j, in graph):
        print(*line)
#############################
from itertools import permutations

graph = 'HD DA AC CB BH HF FE GE GA GC'.split()
matrix = '368 34 126 27 67 135 458 17'.split()

print(*range(1,10))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j, in graph):
        print(*line)
###########################
def convert(num, sys):
    res = ''
    while num:
        res += str(num % sys)
        num //= sys
    return res[::-1] if res else 0

ans = []

for N in range(1, 10_000):
    R = convert(N, 3)
    if N % 3 == 0:
        R = '1' + R + '02'
    else:
        R = R + convert(N % 3 * 4, 3)
    R = int(R, 3)
    if N in (6, 12):
        print(R)
    if R < 199:
        ans.append(N)

print(max(ans))
###########################
from turtle import *

screensize(10_000, 10_000)
tracer(0)
lt(90)
m = 10

for i in range(8):
    fd(16 * m)
    rt(90)
    fd(22 * m)
    rt(90)

up()
fd(5 * m)
rt(90)
fd(5 * m)
lt(90)
down()

for i in range(8):
    fd(52 * m)
    rt(90)
    fd(77 * m)
    rt(90)

for x in range(5, 23):
    for y in range(5, 17):
        teleport(x * m, y * m)
        dot(3, 'red')

update()
done()
print(17 * 11)
#########################################
from itertools import *
from string import printable as alph

cnt = 0
for val in product(alph[:9], repeat = 5):
    val = ''.join(val)
    if val[0] != '0' and val.count('5') == 1  and "00" not in val and "11" not in val and "22" not in val and "33" not in val \
            and "44" not in val and "55" not in val and "66" not in val and "77" not in val and "88" not in val:
        cnt += 1

print(cnt)
########################################
