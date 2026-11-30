ans = []

for N in range(1, 10_000):
    R = f"{N:b}"
    if N % 2 == 0:
        R = R + '0'
    else:
        R = R + '1'
    if R.count('1') % 3 == 0:
        R = '11' + R[2:]
    else:
        R = '10' + R[2:]
    R = int(R, 2)
    if R >= 26:
        ans.append(N)

print(min(ans))
##############################
ans = []

for N in range(1, 10_000):
    R = f"{N:o}"
    B = R.count('2') + R.count('4') + R.count('6')
    if B % 2 == 0:
        R = f'{((N % 8) * 5):o}' + R
    else:
        R = R[-3:] + '46'
    R = int(R, 8)
    if N in (12, 777):
        print(R, N)
    if R == N:
        ans.append(N)

print(N)
###############################
num = 5**2022 - 2 * 5**1010 + 25**850 + 2500
cnt = 0
while num:
    if num % 5 == 4: cnt += 1
    num //= 5
print(cnt)
##############################
from itertools import *

ans = []
for pos, val in enumerate(product('АВОРТ', repeat=6), start = 1):
    val = ''.join(val)
    if val == "ВОРОТА":
        ans.append(pos)
print(ans)
###########################
from itertools import *

ans = []
for pos, val in enumerate(product('АКЛМНЯ', repeat=5), start = 1):
    val = ''.join(val)
    if val[:2] == "КМ":
        ans.append(pos)
print(min(ans))
#########################
from itertools import *
alph = sorted('ЯНВАРЬ')
ans = []
for pos, val in enumerate(product(alph, repeat=5), start = 1):
    val = ''.join(val)
    if val[0] != 'Я' and val.count('Ь') <= 1 and val[:2] != 'ЯЯ' and val[1:3] != 'ЯЯ' and val[2:4] != 'ЯЯ' and val[3:] != 'ЯЯ':
        ans.append(pos)
print(max(ans))
########################
from itertools import *
alph = sorted('ПОБЕДА')
ans = []
for pos, val in enumerate(product(alph, repeat=6), start = 1):
    val = ''.join(val)
    if val[0] == 'О' and val.count('П') == 1 and val.count('Б') == 1 and val.count('Е') == 1 and val.count('Д') == 1 and val.count('А') == 1:
        if pos % 2 == 0:
            ans.append(pos)
print(max(ans))