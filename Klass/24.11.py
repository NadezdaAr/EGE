from enum import nonmember
from turtle import *

screensize(10_000, 10_000)
tracer(0)
lt(90)
m = 10

for i in range(2):
    fd(3 * m)
    rt(90)
    fd(20 * m)
    rt(90)

up()
back(8 * m)
rt(90)
fd(9 * m)
lt(90)
down()

for i in range(2):
    fd(16 * m)
    rt(90)
    fd(8 * m)
    rt(90)

for x in range(9, 18):
    for y in range(0, 4):
        teleport(x * m, y * m)
        dot(3, 'red')

update()
done()
#################################################
ans = []

def convert(num, sys):
    res = ''
    while num:
        res += str(num % sys)
        num //= sys
    return res[::-1] if res else '0'

for N in range(1, 10_000):
    R = convert(N, 3)
    if N % 3 == 0:
        R = R + R[-2:]
    else:
        M = (int(R.count('1')) + int(R.count('2')) * 2) * 3
        T = convert(M, 3)
        R = R + T
    R = int(R, 3)
    if R > 208 and R % 2 !=0:
        ans.append(R)

print(min(ans))
####################################################3
ans = []

for N in range(1, 10_000):
    R = f'{N:b}'
    if N % 3 == 0:
        R = R + R[-3:]
    else:
        V = (N % 3) * 3
        V = f'{V:b}'
        R = R + V
    R = int(R, 2)
    if R == 129 or R == 131:
        ans.append(N)

print(N)