from itertools import permutations

ans = 0
for val in set(permutations('ВОРОТА')):
    val = ''.join(val)
    if  'ОА' not in val and 'АО' not in val and 'ОО' not in val:
        ans += 1
print(ans)
#################################3
from itertools import permutations

ans = 0
for val in set(permutations('ЛЕВИОСА')):
    val = ''.join(val)
    if val[0] not in 'ЕИОА' and val[3] not in 'ЛВС':
            ans += 1
print(ans)
##########################33333##
from itertools import permutations

ans = 0
for val in set(permutations('ЗАПИСЬ')):
    val = ''.join(val)
    if val[0] != 'Ь':
        for i in 'АИ':
            val = val.replace(i, '*')
        if '*Ь' not in val:
            ans +=1
print(ans)
#######################################
from itertools import permutations

ans = 0
for val in set(permutations('ПРОБНИК')):
    val = ''.join(val)
    if val[0] in 'ПРБНК' and val[-1] not in 'ОИ':
        for i in 'ОИ':
            val = val.replace(i, '*')
        if '**' not in val:
            ans += 1
print(ans)
#######################################
from itertools import permutations
from string import printable as alph

ans = 0
for val in set(permutations(alph[:10], r=6)):
    val = ''.join(val)
    if val[0] != '0' and int(val) % 4 == 0:
        for i in alph[:10:2]:
            val = val.replace(i, '*')
        if '**' not in val:
                ans += 1
print(ans)
###################################
from itertools import permutations

ans = 0
for val in set(permutations('РОСОМАХА', r=8)):
    val = ''.join(val)
    for i in 'АО':
        val = val.replace(i, '*')
    for i in 'РСМХ':
        val = val.replace(i, '!')
    if '**' not in val and '!!' not in val:
            ans += 1
print(ans)
##################################
from itertools import permutations

ans = 0
for val in set(permutations('АМФИБРАХИЙ')):
    val = ''.join(val)
    if val[len(val) // 2 - 1: len(val) // 2 + 1] == 'БР':
        ans += 1
print(ans)
###################################
from itertools import permutations

ans = 0
for val in set(permutations('ХОЧУ СОТКУ')):
    val = ''.join(val)
    if val[0] != 'У' and ' У' not in val:
        if val[0] != ' ' and val[-1] != ' ':
            ans += 1
print(ans - 1)