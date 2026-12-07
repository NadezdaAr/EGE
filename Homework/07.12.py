from itertools import permutations

cnt = 0
for val in set(permutations('КИДАЛА', r = 5)):
    val = ''.join(val)
    if 'АА' not in val :
        cnt +=1
print(cnt)
#####################################
from itertools import product
from string import printable as alph

ans = 0
for val in product(alph[:12], repeat=7):
    val = ''.join(val)
    if val.count('b') == 2 and val[0] != '0':
        for i in val:
            if int(i, 12) % 2 == 0:
                val = val.replace(i, '*')
            else:
                val = val.replace(i, '!')
        if val == '*!*!*!*' or val == '!*!*!*!':
            ans += 1
print(ans)
#######################################
from itertools import permutations

cnt = 0
for val in set(permutations('ПАРИЖАНКА')):
    val = ''.join(val)
    for i in 'АИ':
        val = val.replace(i, '*')
    if val.count('**') == 1 and val.count('***') == 0:
        cnt += 1
print(cnt)
######################################
from itertools import permutations

cnt = 0
for val in set(permutations('СОРТИРОВКА')):
    val = ''.join(val)
    for i in 'ОИА':
        val = val.replace(i, '*')
    for i in 'СРТВК':
        val = val.replace(i, '!')
    if '***' not in val and '!!!' not in val:
        cnt += 1
print(cnt)
####################################
from itertools import product
from string import printable as alph

ans = 0
for val in product(alph[:2], repeat=16):
    val = ''.join(val)
    if val[0] != '0' and val.count('1') % 3 == 0:
        ans += 1
print(ans)
#####################################
from itertools import product

ans = []
for pos, val in enumerate(product(sorted('БМЮРН'), repeat = 6), start = 1):
    if val[0] != 'М' and val.count('Р') >= 2 and 'Ю' not in val:
        ans.append(pos)
print(ans)