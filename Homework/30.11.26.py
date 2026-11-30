ans = []

for N in range(1, 10_000):
    R = f'{N:b}'
    if N % 2 == 0:
        R = '10' + R
    else:
        R = '1' + R + '01'
    R = int(R, 2)
    if N in (4, 5):
        print(R)
    if N >= 17:
        ans.append(R)
print(min(ans))
##############################
ans = []
for x in range(1, 2031):
    num = 7 ** 170 + 7 ** 100 - x
    cnt = 0
    while num:
        if num % 7 == 0: cnt += 1
        num //= 7
    if cnt == 70: ans.append(x)
print(max(ans))
##############################
from itertools import product

ans = []
lol = sorted('СОЛНЦЕ')
for pos, val in enumerate(product(lol, repeat = 6), start = 1):
    val = ''.join(val)
    if val[0] != 'Ц' and val.count('Ц') == 1 and val.count('Н') == 1 and val[0] != 'Н':
        ans.append(pos)
print(max(ans))
##########################3
from itertools import product

ans = []
lol = sorted('АПРЕЛЬ')
for pos, val in enumerate(product(lol, repeat = 6), start = 1):
    val = ''.join(val)
    if val[0] not in 'АЛ' and val.count('П') >= 2 :
        ans.append(pos)
print(min(x for x in ans if x % 2 != 0))
############################3
from string import printable as alph
from itertools import product

ans = 0
for val in product(alph[:7], repeat = 5):
    val = ''.join(val)
    if val.count('0') == 1 and val.count('1') <= 2 and val[0] != '0':
        ans += 1
print(ans)
###########################
